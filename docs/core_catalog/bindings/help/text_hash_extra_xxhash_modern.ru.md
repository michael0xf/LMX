# text_hash_extra:xxhash_modern — справка по методам

Закреплённая версия исходников: `0.8.4`. Лицензия: BSD-2-Clause.

<a id="example"></a>
## Пример на LMX · `XXH32`

Вычислим 32-битный хеш трёх байтов ASCII `abc` с начальным значением 0.

```lm2
TextHash:
    const: @: bytes
    return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        size_t: length := 3
        hash\xxhash_modern\XXH32_hash_t: seed := 0
        return: hash\xxhash_modern\XXH32(bytes length seed)
```

Получим 852579327. Для воспроизводимого сравнения нужны те же байты, длина и начальное значение.

[`XXH32`](#method-capi_327485432ae5d732)

## Практические примеры

- [Хешировать байты после нулевого значения](#scenario-xxhash-binary-length)
- [Сохранить 128-битный хеш в переносимом виде](#scenario-xxhash-canonical-128)
- [Снять промежуточный хеш и продолжить поток](#scenario-xxhash-stream-snapshot)

## Примеры вызовов

[`XXH32_createState`](#worked-capi_5f5baa759e6ce78c) · [`XXH32_digest`](#worked-capi_b75898e006e14d91) · [`XXH32_hashFromCanonical`](#worked-capi_1a816a8a97e669ae) · [`XXH3_64bits_reset`](#worked-capi_e1a146a1d437ea73)

[`XXH3_generateSecret`](#worked-capi_8cc758caf46133f6) · [`XXH64_createState`](#worked-capi_ad37dd8a3a733aff) · [`XXH64_digest`](#worked-capi_0dc543cb77af2d6b) · [`XXH_mult32to64`](#worked-capi_fc3a42549028395c)

[`XXH_versionNumber`](#worked-capi_040781edb2982009)

## Как читать справку

В форме вызова `input_` обозначает значение из таблицы аргументов. До вызова подготовьте объекты и буферы. Сохраняйте их, пока библиотека ими пользуется.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени и типу аргумента с учётом того, что делает функция. Ссылки на исходники приведены под её описанием.

<a id="method-capi_7da40c924800d3bd"></a>
## `XXH128`

Вычисляет битовый хеш 128 для `data` с помощью XXH3.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `len` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `seed` | `XXH64_hash_t` | Битовое начальное значение 64 для предсказуемого изменения вывода хеша. |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128 ( XXH_NOESCAPE const void * data , size_t len , XXH64_hash_t seed )
```

**Результат:** Вычисленное значение 128-bit XXH3.

**Форма вызова [`XXH128`](../hash.lm2#L1923):**

```lm2
hash\xxhash_modern\XXH128(input_data input_len input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предварительно:
memory между `data` и `data` + `len`  должна быть допустимой, читаемой и непрерывной. Однако если `len` — это `0`, `data` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:7328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7328) · [Адаптер LMX: hash.lm2:1912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

Источник: [xxhash.h:1815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1815) · [Адаптер LMX: hash.lm2:1912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912) · [xxhash.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1831) · [Адаптер LMX: hash.lm2:1912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1831 (xxhash_modern: XXH128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1831) · [Адаптер LMX: hash.lm2:1912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)


<a id="method-capi_a977de4c77947022"></a>
## `XXH128_canonicalFromHash`

Преобразует `XXH128_hash_t` в `XXH128_canonical_t` с прямым порядком байтов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@XXH_NOESCAPE_XXH128_canonical_t` | pointer `XXH128_canonical_t`, который необходимо сохранить. |
| `hash` | `XXH128_hash_t` | `XXH128_hash_t`, который необходимо преобразовать. |

```c
XXH_PUBLIC_API void XXH128_canonicalFromHash ( XXH_NOESCAPE XXH128_canonical_t * dst , XXH128_hash_t hash )
```

**Нативный результат:** `void`.

**Форма вызова [`XXH128_canonicalFromHash`](../hash.lm2#L1694):**

```lm2
hash\xxhash_modern\XXH128_canonicalFromHash(input_dst input_hash)
```

<details>
<summary>Подробности из документации библиотеки</summary>

dst не должен быть `NULL`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

</details>

**Реализация в заголовке:** [xxhash.h:7422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7422) · [Адаптер LMX: hash.lm2:1687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1687)

Источник: [xxhash.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1601) · [Адаптер LMX: hash.lm2:1687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1687) · [xxhash.h:1611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1611) · [Адаптер LMX: hash.lm2:1687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1687)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1611 (xxhash_modern: XXH128_canonicalFromHash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1611) · [Адаптер LMX: hash.lm2:1687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1687)

<a id="scenario-xxhash-canonical-128"></a>
**Сохранить 128-битный хеш в переносимом виде**

Вычислим XXH3 для имени asset/texture.png и преобразуем 128-битный результат в канонические 16 байтов.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/hash.lm2"
include: "../bindings/extensions/xxhash_modern.lm2"

XxhashCanonical128:
    return: int
    run:
        []char: name := "asset/texture.png"
        hash\xxhash_modern\XXH128_hash_t: value := hash\XXH3_128bits(@name[0] 17)
        XxhashNative\Canonical128: bytes
        hash\XXH128_canonicalFromHash(@bytes value)
        hash\xxhash_modern\XXH128_hash_t: restored := hash\XXH128_hashFromCanonical(@bytes)
        if: restored\low64 != value\low64 || restored\high64 != value\high64
            return: 1
        if: bytes\digest[0] != ((value\high64 >> 56) & 255)
            return: 1
        if: bytes\digest[15] != (value\low64 & 255)
            return: 1
        Standard\puts("xxhash-canonical-128: ok")
        return: 0
```

Обратное преобразование восстанавливает обе 64-битные половины. Первым записан старший байт старшей половины, поэтому сохранённое представление не зависит от порядка байтов процессора.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_82050e4386a73973"></a>
## `XXH128_cmp`

Сравнивает два `XXH128_hash_t`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h128_1` | `@XXH_NOESCAPE_const_void` | Левое значение |
| `h128_2` | `@XXH_NOESCAPE_const_void` | Значение правой стороны |

**Тип результата LMX:** `XXH_PUREF_int`.

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_cmp ( XXH_NOESCAPE const void * h128_1 , XXH_NOESCAPE const void * h128_2 )
```

**Результат:** >0, если `h128_1`  > `h128_2`
=0 if `h128_1` == `h128_2`
<0 if `h128_1`  < `h128_2`

**Форма вызова [`XXH128_cmp`](../hash.lm2#L2791):**

```lm2
hash\xxhash_modern\XXH128_cmp(input_h128_1 input_h128_2)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Этот компаратор совместим с `qsort()`/`bsearch()`. стандартной библиотеки stdlib.

</details>

**Реализация в заголовке:** [xxhash.h:7408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7408) · [Адаптер LMX: hash.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2782)

Источник: [xxhash.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1582) · [Адаптер LMX: hash.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2782) · [xxhash.h:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1594) · [Адаптер LMX: hash.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2782)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1594 (xxhash_modern: XXH128_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1594) · [Адаптер LMX: hash.lm2:2782](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2782)


<a id="method-capi_f83924b708b24616"></a>
## `XXH128_hashFromCanonical`

Преобразует `XXH128_canonical_t` в собственный `XXH128_hash_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@XXH_NOESCAPE_const_XXH128_canonical_t` | `XXH128_canonical_t` для конвертации. |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128_hashFromCanonical ( XXH_NOESCAPE const XXH128_canonical_t * src )
```

**Результат:** Преобразованный хеш.

**Форма вызова [`XXH128_hashFromCanonical`](../hash.lm2#L2730):**

```lm2
hash\xxhash_modern\XXH128_hashFromCanonical(input_src)
```

<details>
<summary>Подробности из документации библиотеки</summary>

src не должен быть `NULL`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

</details>

**Реализация в заголовке:** [xxhash.h:7435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7435) · [Адаптер LMX: hash.lm2:2723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2723)

Источник: [xxhash.h:1613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1613) · [Адаптер LMX: hash.lm2:2723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2723) · [xxhash.h:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1624) · [Адаптер LMX: hash.lm2:2723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2723)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1624 (xxhash_modern: XXH128_hashFromCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1624) · [Адаптер LMX: hash.lm2:2723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2723)


<a id="method-capi_b00a50d9054b3b6e"></a>
## `XXH128_isEqual`

Проверьте равенство двух значений XXH128_hash_t.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `h1` | `XXH128_hash_t` | Битовое хеш-значение 128. |
| `h2` | `XXH128_hash_t` | Еще одно битовое хеш-значение 128. |

**Тип результата LMX:** `XXH_PUREF_int`.

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_isEqual ( XXH128_hash_t h1 , XXH128_hash_t h2 )
```

**Результат:** `1`, если `h1` и `h2` равны.
`0`, если это не так.

**Форма вызова [`XXH128_isEqual`](../hash.lm2#L721):**

```lm2
hash\xxhash_modern\XXH128_isEqual(input_h1 input_h2)
```

**Реализация в заголовке:** [xxhash.h:7397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7397) · [Адаптер LMX: hash.lm2:712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-712)

Источник: [xxhash.h:1571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1571) · [Адаптер LMX: hash.lm2:712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-712) · [xxhash.h:1580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1580) · [Адаптер LMX: hash.lm2:712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-712)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1580 (xxhash_modern: XXH128_isEqual)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1580) · [Адаптер LMX: hash.lm2:712](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-712)


<a id="method-capi_53d980204113a47b"></a>
## `XXH128_mix32B`

Немного медленнее, чем XXH3_mix16B, но лучше обрабатывает умножение на ноль.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `XXH128_hash_t` | Текущий двухсловный 128-битный накопитель для объединения со следующими 32 входными байтами. † |
| `input_1` | `const: @xxh_u8` | Одна из двух 16-байтных входных областей, объединяемых с накопителем. † |
| `input_2` | `const: @xxh_u8` | Одна из двух 16-байтных входных областей, объединяемых с накопителем. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH128_mix32B ( XXH128_hash_t acc , const xxh_u8 * input_1 , const xxh_u8 * input_2 , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Форма вызова [`XXH128_mix32B`](../hash.lm2#L1211):**

```lm2
hash\xxhash_modern\XXH128_mix32B(input_acc input_input_1 input_input_2 input_secret input_seed)
```

**Реализация в заголовке:** [xxhash.h:7064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064) · [Адаптер LMX: hash.lm2:1197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1197)

Источник: [xxhash.h:7060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7060) · [Адаптер LMX: hash.lm2:1197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1197) · [xxhash.h:7064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064) · [Адаптер LMX: hash.lm2:1197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1197)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7064 (xxhash_modern: XXH128_mix32B)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7064) · [Адаптер LMX: hash.lm2:1197](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1197)


<a id="method-capi_327485432ae5d732"></a>
## `XXH32`

Вычисляет битовый хэш 32 для `input` с помощью xxHash32.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |
| `seed` | `XXH32_hash_t` | Битовое начальное значение 32 для предсказуемого изменения вывода хеша. |

**Тип результата LMX:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32 ( const void * input , size_t length , XXH32_hash_t seed )
```

**Результат:** Вычисленное значение 32-bit xxHash32.

**Форма вызова [`XXH32`](../hash.lm2#L1460):**

```lm2
hash\xxhash_modern\XXH32(input_input input_length input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3207) · [Адаптер LMX: hash.lm2:1449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1449)

Источник: [xxhash.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-628) · [Адаптер LMX: hash.lm2:1449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1449) · [xxhash.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-644) · [Адаптер LMX: hash.lm2:1449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1449)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:644 (xxhash_modern: XXH32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-644) · [Адаптер LMX: hash.lm2:1449](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1449)

<a id="scenario-xxhash-binary-length"></a>
**Хешировать байты после нулевого значения**

Возьмём четыре байта: a, b, 0 и c. Передадим XXH32 явную длину, чтобы нулевой байт не обрезал сообщение как строковый терминатор.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/hash.lm2"

XxhashBinaryLength:
    return: int
    run:
        []char: known := "abc"
        []uchar: bytes := [97 98 0 99]
        hash\xxhash_modern\XXH32_hash_t: whole := hash\XXH32(@bytes[0] 4 0)
        hash\xxhash_modern\XXH32_hash_t: prefix := hash\XXH32(@bytes[0] 2 0)
        if: whole = prefix || hash\XXH32(@known[0] 3 0) != 0x32d153ff
            return: 1
        if: hash\XXH32(@bytes[0] 4 42) = whole
            return: 1
        Standard\puts("xxhash-binary-length: ok")
        return: 0
```

Хеш четырёх байтов отличается от хеша первых двух. Дополнительный известный вектор «abc» даёт 0x32D153FF при seed=0.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_f930caf481ee0e13"></a>
## `XXH32_canonicalFromHash`

Преобразует `XXH32_hash_t` в `XXH32_canonical_t` с прямым порядком байтов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@XXH32_canonical_t` | pointer `XXH32_canonical_t`, который необходимо сохранить. |
| `hash` | `XXH32_hash_t` | `XXH32_hash_t`, который необходимо преобразовать. |

```c
XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )
```

**Нативный результат:** `void`.

**Форма вызова [`XXH32_canonicalFromHash`](../hash.lm2#L1625):**

```lm2
hash\xxhash_modern\XXH32_canonicalFromHash(input_dst input_hash)
```

<details>
<summary>Подробности из документации библиотеки</summary>

dst не должен быть `NULL`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

</details>

**Реализация в заголовке:** [xxhash.h:3324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3324) · [Адаптер LMX: hash.lm2:1618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1618)

Источник: [xxhash.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-759) · [Адаптер LMX: hash.lm2:1618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1618) · [xxhash.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-770) · [Адаптер LMX: hash.lm2:1618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1618)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:770 (xxhash_modern: XXH32_canonicalFromHash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-770) · [Адаптер LMX: hash.lm2:1618](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1618)


<a id="method-capi_5218d1d4ff9231ce"></a>
## `XXH32_consumeLong`

Потребляет блок данных для XXH32().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `xxh_u32_ptr_XXH_RESTRICT` | Входные и выходные элементы накопителя, обновляемые при обработке длинных входных блоков. † |
| `input` | `xxh_u8_const_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `align` | `XXH_alignment` | Признак соответствия входного адреса требованиям выравнивания машинной загрузки. † |

**Тип результата LMX:** `const: @xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH32_consumeLong ( xxh_u32 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

**Результат:** конечный pointer ввода.

**Форма вызова [`XXH32_consumeLong`](../hash.lm2#L2508):**

```lm2
hash\xxhash_modern\XXH32_consumeLong(input_acc input_input input_len input_align)
```

**Реализация в заголовке:** [xxhash.h:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037) · [Адаптер LMX: hash.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2494)

Источник: [xxhash.h:3030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3030) · [Адаптер LMX: hash.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2494) · [xxhash.h:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037) · [Адаптер LMX: hash.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2494)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3037 (xxhash_modern: XXH32_consumeLong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3037) · [Адаптер LMX: hash.lm2:2494](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2494)


<a id="method-capi_f0ff099a1bef78b9"></a>
## `XXH32_copyState`

Копирует один `XXH32_state_t` в другой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst_state` | `@XXH32_state_t` | Состояние, в которое необходимо скопировать. |
| `src_state` | `const: @XXH32_state_t` | Штат, из которого осуществляется копирование. |

```c
XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )
```

**Нативный результат:** `void`.

**Форма вызова [`XXH32_copyState`](../hash.lm2#L1667):**

```lm2
hash\xxhash_modern\XXH32_copyState(input_dst_state input_src_state)
```

<details>
<summary>Подробности из документации библиотеки</summary>

dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

предварительно:

</details>

**Реализация в заголовке:** [xxhash.h:3242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3242) · [Адаптер LMX: hash.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1660)

Источник: [xxhash.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-680) · [Адаптер LMX: hash.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1660) · [xxhash.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-688) · [Адаптер LMX: hash.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1660)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:688 (xxhash_modern: XXH32_copyState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-688) · [Адаптер LMX: hash.lm2:1660](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1660)


<a id="method-capi_5f5baa759e6ce78c"></a>
## `XXH32_createState`

Выделяет `XXH32_state_t`.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@XXH_MALLOCF_XXH32_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH32_state_t * XXH32_createState ( void )
```

**Результат:** Выделенный pointer `XXH32_state_t` в случае успеха.
`NULL` при сбое.

**Форма вызова [`XXH32_createState`](../hash.lm2#L2647):**

```lm2
hash\xxhash_modern\XXH32_createState()
```

<a id="worked-capi_5f5baa759e6ce78c"></a>
**Пример на LMX · `XXH32_createState`**

Сохраним адрес, возвращённый `XXH32_createState`, и проверим его перед обращением к данным.

```lm2
@hash\xxhash_modern\XXH_MALLOCF_XXH32_state_t: address := hash\xxhash_modern\XXH32_createState()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: необходимо освободить с помощью XXH32_freeState().

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3230) · [Адаптер LMX: hash.lm2:2640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640)

Источник: [xxhash.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-656) · [Адаптер LMX: hash.lm2:2640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640) · [xxhash.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-666) · [Адаптер LMX: hash.lm2:2640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:666 (xxhash_modern: XXH32_createState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-666) · [Адаптер LMX: hash.lm2:2640](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2640)


<a id="method-capi_b75898e006e14d91"></a>
## `XXH32_digest`

Возвращает рассчитанное значение хеш-функции из `XXH32_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `const: @XXH32_state_t` | Структура состояния, на основе которой вычисляется хэш. |

**Тип результата LMX:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_digest ( const XXH32_state_t * statePtr )
```

**Результат:** Вычисленное значение 32-bit xxHash32 из этого состояния.

**Форма вызова [`XXH32_digest`](../hash.lm2#L2815):**

```lm2
hash\xxhash_modern\XXH32_digest(input_statePtr)
```

<a id="worked-capi_b75898e006e14d91"></a>
**Пример на LMX · `XXH32_digest`**

Соберём входные данные для `XXH32_digest` в одном описании метода.

```lm2
ReadXXH32Digest:
    const: @hash\xxhash_modern\XXH32_state_t: statePtr
    return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        return: hash\xxhash_modern\XXH32_digest(statePtr)
```

При вызове `run` получим значение типа `XXH_PUREF_XXH32_hash_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
Вызов XXH32_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3305) · [Адаптер LMX: hash.lm2:2808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2808)

Источник: [xxhash.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-731) · [Адаптер LMX: hash.lm2:2808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2808) · [xxhash.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-747) · [Адаптер LMX: hash.lm2:2808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2808)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:747 (xxhash_modern: XXH32_digest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-747) · [Адаптер LMX: hash.lm2:2808](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2808)


<a id="method-capi_4857118e968f6b43"></a>
## `XXH32_endian_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed` | `xxh_u32` | Начальное значение, примешиваемое к вычислению хеша. † |
| `align` | `XXH_alignment` | Признак соответствия входного адреса требованиям выравнивания машинной загрузки. † |

**Тип результата LMX:** `XXH_PUREF_xxh_u32`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_endian_align ( const xxh_u8 * input , size_t len , xxh_u32 seed , XXH_alignment align )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Форма вызова [`XXH32_endian_align`](../hash.lm2#L2211):**

```lm2
hash\xxhash_modern\XXH32_endian_align(input_input input_len input_seed input_align)
```

**Реализация в заголовке:** [xxhash.h:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181) · [Адаптер LMX: hash.lm2:2199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199)

Источник: [xxhash.h:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181) · [Адаптер LMX: hash.lm2:2199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3181 (xxhash_modern: XXH32_endian_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3181) · [Адаптер LMX: hash.lm2:2199](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2199)


<a id="method-capi_07a17da11114e842"></a>
## `XXH32_freeState`

Освобождает `XXH32_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | pointer на `XXH32_state_t`, выделенный с помощью `XXH32_createState`(). |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )
```

**Результат:** `XXH_OK`.

**Форма вызова [`XXH32_freeState`](../hash.lm2#L2677):**

```lm2
hash\xxhash_modern\XXH32_freeState(input_statePtr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: `statePtr` должен быть выделен с помощью XXH32_createState().

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3235) · [Адаптер LMX: hash.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2670)

Источник: [xxhash.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-667) · [Адаптер LMX: hash.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2670) · [xxhash.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-679) · [Адаптер LMX: hash.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2670)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:679 (xxhash_modern: XXH32_freeState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-679) · [Адаптер LMX: hash.lm2:2670](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2670)


<a id="method-capi_1a816a8a97e669ae"></a>
## `XXH32_hashFromCanonical`

Преобразует `XXH32_canonical_t` в собственный `XXH32_hash_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `const: @XXH32_canonical_t` | `XXH32_canonical_t` для конвертации. |

**Тип результата LMX:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )
```

**Результат:** Преобразованный хеш.

**Форма вызова [`XXH32_hashFromCanonical`](../hash.lm2#L2803):**

```lm2
hash\xxhash_modern\XXH32_hashFromCanonical(input_src)
```

<a id="worked-capi_1a816a8a97e669ae"></a>
**Пример на LMX · `XXH32_hashFromCanonical`**

Соберём входные данные для `XXH32_hashFromCanonical` в одном описании метода.

```lm2
ReadXXH32HashFromCanonical:
    const: @hash\xxhash_modern\XXH32_canonical_t: src
    return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        return: hash\xxhash_modern\XXH32_hashFromCanonical(src)
```

При вызове `run` получим значение типа `XXH_PUREF_XXH32_hash_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

src не должен быть `NULL`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

</details>

**Реализация в заголовке:** [xxhash.h:3331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3331) · [Адаптер LMX: hash.lm2:2796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2796)

Источник: [xxhash.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-772) · [Адаптер LMX: hash.lm2:2796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2796) · [xxhash.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-784) · [Адаптер LMX: hash.lm2:2796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2796)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:784 (xxhash_modern: XXH32_hashFromCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-784) · [Адаптер LMX: hash.lm2:2796](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2796)


<a id="method-capi_2ee85297ab4566e6"></a>
## `XXH32_initAccs`

Устанавливает начальное состояние аккумулятора для XXH32().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `@xxh_u32` | Выходной массив для инициализированных элементов накопителя хеша. † |
| `seed` | `xxh_u32` | Начальное значение, примешиваемое к вычислению хеша. † |

```c
XXH_FORCE_INLINE void XXH32_initAccs ( xxh_u32 * acc , xxh_u32 seed )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH32_initAccs`](../hash.lm2#L2241):**

```lm2
hash\xxhash_modern\XXH32_initAccs(input_acc input_seed)
```

**Реализация в заголовке:** [xxhash.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021) · [Адаптер LMX: hash.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2234)

Источник: [xxhash.h:3016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3016) · [Адаптер LMX: hash.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2234) · [xxhash.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021) · [Адаптер LMX: hash.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2234)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3021 (xxhash_modern: XXH32_initAccs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3021) · [Адаптер LMX: hash.lm2:2234](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2234)


<a id="method-capi_e6443bdf92ae6edc"></a>
## `XXH32_mergeAccs`

Объединяет дорожки аккумулятора для XXH32().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `const: @xxh_u32` | Входные элементы накопителя, сворачиваемые в итоговое объединённое состояние хеша. † |

**Тип результата LMX:** `XXH_PUREF_xxh_u32`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_mergeAccs ( const xxh_u32 * acc )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Форма вызова [`XXH32_mergeAccs`](../hash.lm2#L2826):**

```lm2
hash\xxhash_modern\XXH32_mergeAccs(input_acc)
```

**Реализация в заголовке:** [xxhash.h:3064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064) · [Адаптер LMX: hash.lm2:2820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2820)

Источник: [xxhash.h:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3059) · [Адаптер LMX: hash.lm2:2820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2820) · [xxhash.h:3064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064) · [Адаптер LMX: hash.lm2:2820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2820)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3064 (xxhash_modern: XXH32_mergeAccs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3064) · [Адаптер LMX: hash.lm2:2820](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2820)


<a id="method-capi_7ed9c99e4054dc25"></a>
## `XXH32_reset`

Сбрасывает `XXH32_state_t`, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | Структура состояния для сброса. |
| `seed` | `XXH32_hash_t` | Начальное значение 32 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_reset ( XXH32_state_t * statePtr , XXH32_hash_t seed )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH32_reset`](../hash.lm2#L1639):**

```lm2
hash\xxhash_modern\XXH32_reset(input_statePtr input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
Примечание. Эта function сбрасывает и устанавливает состояние. Вызовите его перед `XXH32_update`().

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3248) · [Адаптер LMX: hash.lm2:1630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1630)

Источник: [xxhash.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-690) · [Адаптер LMX: hash.lm2:1630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1630) · [xxhash.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-706) · [Адаптер LMX: hash.lm2:1630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1630)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:706 (xxhash_modern: XXH32_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-706) · [Адаптер LMX: hash.lm2:1630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1630)


<a id="method-capi_afd807ac54ad629a"></a>
## `XXH32_update`

Потребляет блок от `input` до `XXH32_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | Структура состояния, которую необходимо обновить. |
| `input` | `const: @` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_update ( XXH32_state_t * statePtr , const void * input , size_t length )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH32_update`](../hash.lm2#L1655):**

```lm2
hash\xxhash_modern\XXH32_update(input_statePtr input_input input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

Примечание. Вызовите это для постепенного использования блоков данных.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3259) · [Адаптер LMX: hash.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1644)

Источник: [xxhash.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-708) · [Адаптер LMX: hash.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1644) · [xxhash.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-729) · [Адаптер LMX: hash.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1644)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:729 (xxhash_modern: XXH32_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-729) · [Адаптер LMX: hash.lm2:1644](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1644)


<a id="method-capi_43c05cb1f434a727"></a>
## `XXH3_128bits`

Вычисляет 128-битовый вариант без начального значения XXH3 из `data.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `len` | `size_t` | Длина `data` в byte. |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits ( XXH_NOESCAPE const void * data , size_t len )
```

**Результат:** Вычисленный битовый вариант 128 значения XXH3.

Битовый вариант 128 XXH3 имеет большую надежность, но имеет некоторые накладные расходы для более коротких входных данных.

Это эквивалентно `XXH3_128bits_withSeed`() с начальным значением `0`, однако производительность может быть несколько выше из-за постоянного распространения значений по умолчанию.

**Форма вызова [`XXH3_128bits`](../hash.lm2#L1894):**

```lm2
hash\xxhash_modern\XXH3_128bits(input_data input_len)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: XXH3_128bits_withSeed(), XXH3_128bits_withSecret(): Другие варианты посева
см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:7292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7292) · [Адаптер LMX: hash.lm2:1883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1883)

Источник: [xxhash.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1380) · [Адаптер LMX: hash.lm2:1883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1883) · [xxhash.h:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1398) · [Адаптер LMX: hash.lm2:1883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1883)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1398 (xxhash_modern: XXH3_128bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1398) · [Адаптер LMX: hash.lm2:1883](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1883)


<a id="method-capi_9cd0c73b7a01d08f"></a>
## `XXH3_128bits_digest`

Возвращает вычисленное хеш-значение XXH3 128-bit из `XXH3_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH3_state_t` | Структура состояния, на основе которой вычисляется хэш. |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )
```

**Результат:** Вычисленное хэш-значение XXH3 128-bit для этого состояния.

**Форма вызова [`XXH3_128bits_digest`](../hash.lm2#L2742):**

```lm2
hash\xxhash_modern\XXH3_128bits_digest(input_statePtr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
Вызов XXH3_128bits_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

</details>

**Реализация в заголовке:** [xxhash.h:7377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7377) · [Адаптер LMX: hash.lm2:2735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2735)

Источник: [xxhash.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1549) · [Адаптер LMX: hash.lm2:2735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2735) · [xxhash.h:1564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1564) · [Адаптер LMX: hash.lm2:2735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2735)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1564 (xxhash_modern: XXH3_128bits_digest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1564) · [Адаптер LMX: hash.lm2:2735](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2735)


<a id="method-capi_20769341237e24ab"></a>
## `XXH3_128bits_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed64` | `XXH64_hash_t` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretLen` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `f_hl128` | `XXH3_hashLong128_f` | Обработчик реализации хеширования длинного входа в 128-битный результат. † |

**Тип результата LMX:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_128bits_internal ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong128_f f_hl128 )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_128bits_internal`](../hash.lm2#L1503):**

```lm2
hash\xxhash_modern\XXH3_128bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hl128)
```

**Реализация в заголовке:** [xxhash.h:7268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268) · [Адаптер LMX: hash.lm2:1487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1487)

Источник: [xxhash.h:7268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268) · [Адаптер LMX: hash.lm2:1487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1487)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7268 (xxhash_modern: XXH3_128bits_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7268) · [Адаптер LMX: hash.lm2:1487](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1487)


<a id="method-capi_c295a4eb7bfa9f71"></a>
## `XXH3_128bits_reset`

Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | Структура состояния для сброса. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_128bits_reset`](../hash.lm2#L2711):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset(input_statePtr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
- Эта function сбрасывает `statePtr` и генерирует секрет с parameter по умолчанию.
- Вызовите его перед `XXH3_128bits_update`().
- Дайджест будет эквивалентен `XXH3_128bits()`.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:7343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7343) · [Адаптер LMX: hash.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

Источник: [xxhash.h:1462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1462) · [Адаптер LMX: hash.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704) · [xxhash.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1480) · [Адаптер LMX: hash.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1480 (xxhash_modern: XXH3_128bits_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1480) · [Адаптер LMX: hash.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)


<a id="method-capi_32669b2540cba4e5"></a>
## `XXH3_128bits_reset_withSecret`

Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | Структура состояния для сброса. |
| `secret` | `@XXH_NOESCAPE_const_void` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSecret ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

Имеется ссылка на `secret`, он _должен outlive_ сеанс потоковой передачи хэша.
Подобно одноразовому API, `secretSize` , должно быть >= `XXH3_SECRET_SIZE_MIN`, а качество создаваемых хеш-значений зависит от энтропии секрета (содержимое секрета должно выглядеть как набор случайных byte).
Если вы сомневаетесь в случайности кандидата `secret`, рассмотрите возможность использования вместо него `XXH3_generateSecret()` (см. ниже).

**Форма вызова [`XXH3_128bits_reset_withSecret`](../hash.lm2#L1772):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecret(input_statePtr input_secret input_secretSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:7350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7350) · [Адаптер LMX: hash.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

Источник: [xxhash.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1502) · [Адаптер LMX: hash.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757) · [xxhash.h:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1524) · [Адаптер LMX: hash.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1524 (xxhash_modern: XXH3_128bits_reset_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1524) · [Адаптер LMX: hash.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)


<a id="method-capi_beda811d0ec6b580"></a>
## `XXH3_128bits_reset_withSecretandSeed`

Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | pointer на `XXH3_state_t`, выделенный с помощью `XXH3_createState`(). |
| `secret` | `@XXH_NOESCAPE_const_void` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |
| `seed64` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_128bits_reset_withSecretandSeed`](../hash.lm2#L1814):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: XXH3_64bits_withSecretandSeed(). Контракт идентичен.

Примечание. В более ранней версии этой function (<= v0.8.2) была ошибка, из-за которой она генерировала неправильное значение хеш-function, если `seed` == 0  и `length` < XXH3_MIDSIZE_MAX
 и `secret` отличаются от XXH3_generateSecret_fromSeed().
Как указано в контракте, правильный результат хэширования должен быть таким же, как у XXH3_128bits_withSeed(), если результаты `length` <= XXH3_MIDSIZE_MAX.
, сгенерированные этой старой версией, неверны и, следовательно, несопоставимы.

</details>

**Реализация в заголовке:** [xxhash.h:7364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7364) · [Адаптер LMX: hash.lm2:1801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

Источник: [xxhash.h:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2019) · [Адаптер LMX: hash.lm2:1801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801) · [xxhash.h:2041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2041) · [Адаптер LMX: hash.lm2:1801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2041 (xxhash_modern: XXH3_128bits_reset_withSecretandSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2041) · [Адаптер LMX: hash.lm2:1801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)


<a id="method-capi_c950430659a45a49"></a>
## `XXH3_128bits_reset_withSeed`

Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | Структура состояния для сброса. |
| `seed` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_128bits_reset_withSeed`](../hash.lm2#L1708):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSeed(input_statePtr input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
- Эта function сбрасывает `statePtr` и генерирует секрет из `seed`.
- Вызовите его перед `XXH3_128bits_update`().
- Дайджест будет эквивалентен `XXH3_128bits_withSeed()`.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:7357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7357) · [Адаптер LMX: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

Источник: [xxhash.h:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1482) · [Адаптер LMX: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699) · [xxhash.h:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1501) · [Адаптер LMX: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1501 (xxhash_modern: XXH3_128bits_reset_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1501) · [Адаптер LMX: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)


<a id="method-capi_4eda636f720c2859"></a>
## `XXH3_128bits_update`

Потребляет блок от `input` до `XXH3_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | Структура состояния, которую необходимо обновить. |
| `input` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_update ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_128bits_update`](../hash.lm2#L1744):**

```lm2
hash\xxhash_modern\XXH3_128bits_update(input_statePtr input_input input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Вызовите это, чтобы постепенно использовать блоки данных.

statePtr не должен быть `NULL`.

предварительно:
примечание:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

</details>

**Реализация в заголовке:** [xxhash.h:7371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7371) · [Адаптер LMX: hash.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

Источник: [xxhash.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1526) · [Адаптер LMX: hash.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733) · [xxhash.h:1547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1547) · [Адаптер LMX: hash.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1547 (xxhash_modern: XXH3_128bits_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1547) · [Адаптер LMX: hash.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)


<a id="method-capi_4795460fc2bc5511"></a>
## `XXH3_128bits_withSecret`

Вычисляет 128-битный вариант XXH3 с помощью специального "secret".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `len` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `secret` | `@XXH_NOESCAPE_const_void` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecret ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize )
```

**Результат:** Вычисленный битовый вариант 128 значения XXH3.

Для генерации хеша можно предоставить любой блок byte в виде "secret". Это затрудняет подготовку преднамеренного столкновения внешнему субъекту. Главное условие: `secretSize` *должен* быть достаточно большим (>= `XXH3_SECRET_SIZE_MIN`).

Однако качество секрета влияет на дисперсию алгоритма хеширования. Поэтому секрет _must_ выглядит как набор случайных byte. Избегайте "trivial" или структурированных данных, таких как повторяющиеся последовательности или текстовый документ.

Всякий раз, когда у вас есть сомнения относительно "randomness" большого количества byte, рассмотрите возможность использования вместо него `XXH3_generateSecret`() (см. ниже). Он сгенерирует правильный секрет с высокой энтропией, полученный из набора byte. Еще одним преимуществом использования XXH3_generateSecret() является то, что он гарантирует, что все bit в исходном блоке byte будут влиять на каждый bit вывода.

Это не обязательно так при непосредственном использовании большого количества byte, поскольку при хешировании входных данных _small_ используется только часть секрета.

**Форма вызова [`XXH3_128bits_withSecret`](../hash.lm2#L1983):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecret(input_data input_len input_secret input_secretSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:7301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7301) · [Адаптер LMX: hash.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1961)

Источник: [xxhash.h:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1419) · [Адаптер LMX: hash.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1961) · [xxhash.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1446) · [Адаптер LMX: hash.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1961)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1446 (xxhash_modern: XXH3_128bits_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1446) · [Адаптер LMX: hash.lm2:1961](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1961)


<a id="method-capi_25f409cf9aed049c"></a>
## `XXH3_128bits_withSecretandSeed`

Вычисляет 128-битовый вариант хэша XXH3 `data.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | Сегмент memory, подлежащий хешированию, размером не менее `len` byte. |
| `length` | `size_t` | Длина `data` в byte. |
| `secret` | `@XXH_NOESCAPE_const_void` | Секрет, используемый для предсказуемого изменения результата хеширования. |
| `secretSize` | `size_t` | Длина `secret` в byte (должна быть >= XXH3_SECRET_SIZE_MIN) |
| `seed64` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecretandSeed ( XXH_NOESCAPE const void * input , size_t length , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_128bits_withSecretandSeed`](../hash.lm2#L2051):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input_input input_length input_secret input_secretSize input_seed64)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: XXH3_64bits_withSecretandSeed(): контракт тот же.

</details>

**Реализация в заголовке:** [xxhash.h:7319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7319) · [Адаптер LMX: hash.lm2:2036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2036)

Источник: [xxhash.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1981) · [Адаптер LMX: hash.lm2:2036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2036) · [xxhash.h:1996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1996) · [Адаптер LMX: hash.lm2:2036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2036)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1996 (xxhash_modern: XXH3_128bits_withSecretandSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1996) · [Адаптер LMX: hash.lm2:2036](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2036)


<a id="method-capi_c6ef21c21ae38a99"></a>
## `XXH3_128bits_withSeed`

Вычисляет 128-битовый вариант хэша XXH3 `data.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `seed` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSeed ( XXH_NOESCAPE const void * data , size_t len , XXH64_hash_t seed )
```

**Результат:** Вычисленный битовый вариант 128 значения XXH3.

**Форма вызова [`XXH3_128bits_withSeed`](../hash.lm2#L1932):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSeed(input_data input_len input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание:
семя == 0 дает те же результаты, что и `XXH3_64bits`().

Этот вариант генерирует пользовательский секрет «на лету» на основе секрета по умолчанию, измененного с использованием значения `seed`.

Хотя эта операция выполняется достаточно быстро, учтите, что она не совсем бесплатна.

см.: XXH3_128bits(), XXH3_128bits_withSecret(): Другие варианты посева
см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:7310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7310) · [Адаптер LMX: hash.lm2:1912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

Источник: [xxhash.h:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1399) · [Адаптер LMX: hash.lm2:1912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912) · [xxhash.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1418) · [Адаптер LMX: hash.lm2:1912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1418 (xxhash_modern: XXH3_128bits_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1418) · [Адаптер LMX: hash.lm2:1912](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1912)


<a id="method-capi_ef396c0b182c0973"></a>
## `XXH3_64bits`

Вычисляет 64-битный вариант без начального значения XXH3 хэша `input.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits ( XXH_NOESCAPE const void * input , size_t length )
```

**Результат:** Вычисленное 64-битное хеш-значение XXH3.

**Форма вызова [`XXH3_64bits`](../hash.lm2#L1907):**

```lm2
hash\xxhash_modern\XXH3_64bits(input_input input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

примечание:
Это эквивалентно `XXH3_64bits_withSeed`() с начальным значением `0`, однако производительность может быть несколько выше из-за постоянного распространения значений по умолчанию.

см.:
XXH3_64bits_withSeed(), XXH3_64bits_withSecret(): Другие варианты посева
см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:6469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6469) · [Адаптер LMX: hash.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1898)

Источник: [xxhash.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1127) · [Адаптер LMX: hash.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1898) · [xxhash.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1149) · [Адаптер LMX: hash.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1898)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1149 (xxhash_modern: XXH3_64bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1149) · [Адаптер LMX: hash.lm2:1898](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1898)


<a id="method-capi_51e31110af40536b"></a>
## `XXH3_64bits_digest`

Возвращает вычисленное хеш-значение XXH3 64-bit из `XXH3_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH3_state_t` | Структура состояния, на основе которой вычисляется хэш. |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )
```

**Результат:** Вычисленное хеш-значение XXH3 64-bit для этого состояния.

**Форма вызова [`XXH3_64bits_digest`](../hash.lm2#L2753):**

```lm2
hash\xxhash_modern\XXH3_64bits_digest(input_statePtr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
Вызов XXH3_64bits_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:6877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6877) · [Адаптер LMX: hash.lm2:2746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2746)

Источник: [xxhash.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1342) · [Адаптер LMX: hash.lm2:2746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2746) · [xxhash.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1358) · [Адаптер LMX: hash.lm2:2746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2746)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1358 (xxhash_modern: XXH3_64bits_digest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1358) · [Адаптер LMX: hash.lm2:2746](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2746)


<a id="method-capi_e9ee42fa35beceed"></a>
## `XXH3_64bits_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed64` | `XXH64_hash_t` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretLen` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `f_hashLong` | `XXH3_hashLong64_f` | Обработчик реализации хеширования длинного входа в 64-битный результат. † |

**Тип результата LMX:** `XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_64bits_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong64_f f_hashLong )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_64bits_internal`](../hash.lm2#L1314):**

```lm2
hash\xxhash_modern\XXH3_64bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hashLong)
```

**Реализация в заголовке:** [xxhash.h:6444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444) · [Адаптер LMX: hash.lm2:1298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1298)

Источник: [xxhash.h:6444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444) · [Адаптер LMX: hash.lm2:1298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1298)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6444 (xxhash_modern: XXH3_64bits_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6444) · [Адаптер LMX: hash.lm2:1298](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1298)


<a id="method-capi_e1a146a1d437ea73"></a>
## `XXH3_64bits_reset`

Сбрасывает `XXH3_state_t`, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | Структура состояния для сброса. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_64bits_reset`](../hash.lm2#L2718):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset(input_statePtr)
```

<a id="worked-capi_e1a146a1d437ea73"></a>
**Пример на LMX · `XXH3_64bits_reset`**

Соберём входные данные для `XXH3_64bits_reset` в одном описании метода.

```lm2
ReadXXH364bitsReset:
    @hash\xxhash_modern\XXH_NOESCAPE_XXH3_state_t: statePtr
    return: hash\xxhash_modern\XXH_errorcode
    run:
        return: hash\xxhash_modern\XXH3_64bits_reset(statePtr)
```

При вызове `run` получим значение типа `XXH_errorcode`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
- Эта function сбрасывает `statePtr` и генерирует секрет с parameter по умолчанию.
- Вызовите эту function перед `XXH3_64bits_update`().
- Дайджест будет эквивалентен `XXH3_64bits()`.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:6637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6637) · [Адаптер LMX: hash.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

Источник: [xxhash.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1250) · [Адаптер LMX: hash.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704) · [xxhash.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1269) · [Адаптер LMX: hash.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1269 (xxhash_modern: XXH3_64bits_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1269) · [Адаптер LMX: hash.lm2:2704](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2704)


<a id="method-capi_9d193616e3617606"></a>
## `XXH3_64bits_reset_withSecret`

Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | Структура состояния для сброса. |
| `secret` | `@XXH_NOESCAPE_const_void` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecret ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_64bits_reset_withSecret`](../hash.lm2#L1781):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecret(input_statePtr input_secret input_secretSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
Имеется ссылка на `secret`, он _должен outlive_ сеанс потоковой передачи хэша.

Подобно одноразовому API, `secretSize` , должно быть >= `XXH3_SECRET_SIZE_MIN`, а качество создаваемых хеш-значений зависит от энтропии секрета (содержимое секрета должно выглядеть как набор случайных byte).
Если вы сомневаетесь в случайности кандидата `secret`, рассмотрите возможность использования вместо него `XXH3_generateSecret()` (см. ниже).

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:6646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6646) · [Адаптер LMX: hash.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

Источник: [xxhash.h:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1293) · [Адаптер LMX: hash.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757) · [xxhash.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1317) · [Адаптер LMX: hash.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1317 (xxhash_modern: XXH3_64bits_reset_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1317) · [Адаптер LMX: hash.lm2:1757](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1757)


<a id="method-capi_9ee0059ba486dbb0"></a>
## `XXH3_64bits_reset_withSecretandSeed`

Сбрасывает `XXH3_state_t` с секретными данными, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | pointer на `XXH3_state_t`, выделенный с помощью `XXH3_createState`(). |
| `secret` | `@XXH_NOESCAPE_const_void` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |
| `seed64` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_64bits_reset_withSecretandSeed`](../hash.lm2#L1824):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
```

<details>
<summary>Подробности из документации библиотеки</summary>

см.: XXH3_64bits_withSecretandSeed(). Контракт идентичен.

</details>

**Реализация в заголовке:** [xxhash.h:6669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6669) · [Адаптер LMX: hash.lm2:1801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

Источник: [xxhash.h:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2001) · [Адаптер LMX: hash.lm2:1801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801) · [xxhash.h:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2015) · [Адаптер LMX: hash.lm2:1801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2015 (xxhash_modern: XXH3_64bits_reset_withSecretandSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2015) · [Адаптер LMX: hash.lm2:1801](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1801)


<a id="method-capi_7275c9571c507885"></a>
## `XXH3_64bits_reset_withSeed`

Сбрасывает `XXH3_state_t` с битовым начальным числом 64, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | Структура состояния для сброса. |
| `seed` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_64bits_reset_withSeed`](../hash.lm2#L1716):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSeed(input_statePtr input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
- Эта function сбрасывает `statePtr` и генерирует секрет из `seed`.
- Вызовите эту function перед `XXH3_64bits_update`().
- Дайджест будет эквивалентен `XXH3_64bits_withSeed()`.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:6657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6657) · [Адаптер LMX: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

Источник: [xxhash.h:1271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1271) · [Адаптер LMX: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699) · [xxhash.h:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1291) · [Адаптер LMX: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1291 (xxhash_modern: XXH3_64bits_reset_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1291) · [Адаптер LMX: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1699)


<a id="method-capi_9e4f9a416fc81057"></a>
## `XXH3_64bits_update`

Потребляет блок от `input` до `XXH3_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | Структура состояния, которую необходимо обновить. |
| `input` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_update ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH3_64bits_update`](../hash.lm2#L1753):**

```lm2
hash\xxhash_modern\XXH3_64bits_update(input_statePtr input_input input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

Примечание. Вызовите это для постепенного использования блоков данных.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:6833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6833) · [Адаптер LMX: hash.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

Источник: [xxhash.h:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1319) · [Адаптер LMX: hash.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733) · [xxhash.h:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1340) · [Адаптер LMX: hash.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1340 (xxhash_modern: XXH3_64bits_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1340) · [Адаптер LMX: hash.lm2:1733](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1733)


<a id="method-capi_31b006cbd328e87a"></a>
## `XXH3_64bits_withSecret`

Вычисляет 64-битовый вариант XXH3 с помощью специального "secret".

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `len` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `secret` | `@XXH_NOESCAPE_const_void` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecret ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize )
```

**Результат:** Вычисленное 64-битное хеш-значение XXH3.

**Форма вызова [`XXH3_64bits_withSecret`](../hash.lm2#L2000):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecret(input_data input_len input_secret input_secretSize)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предварительно:
memory между `data` и `data` + `len`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `data` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

Для генерации хеша можно предоставить любой блок byte в виде "secret". Это затрудняет подготовку преднамеренного столкновения внешнему субъекту. Главное условие: `secretSize` *должен* быть достаточно большим (>= `XXH3_SECRET_SIZE_MIN`).

Однако качество секрета влияет на дисперсию алгоритма хеширования. Поэтому секрет _must_ выглядит как набор случайных byte. Избегайте "trivial" или структурированных данных, таких как повторяющиеся последовательности или текстовый документ.

Если у вас есть сомнения по поводу "randomness" большого количества byte, рассмотрите возможность использования вместо него `XXH3_generateSecret`() (см. ниже). Он сгенерирует правильный секрет с высокой энтропией, полученный из набора byte. Еще одним преимуществом использования XXH3_generateSecret() является то, что он гарантирует, что все bit в исходном блоке byte будут влиять на каждый bit вывода.

Это не обязательно так при непосредственном использовании большого количества byte, поскольку при хешировании входных данных _small_ используется только часть секрета.

см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:6476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6476) · [Адаптер LMX: hash.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1987)

Источник: [xxhash.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1186) · [Адаптер LMX: hash.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1987) · [xxhash.h:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1218) · [Адаптер LMX: hash.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1987)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1218 (xxhash_modern: XXH3_64bits_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1218) · [Адаптер LMX: hash.lm2:1987](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1987)


<a id="method-capi_310372fd73f87f1f"></a>
## `XXH3_64bits_withSecretandSeed`

Вычисляет 64/128-битовый вариант хэша XXH3 `data.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `len` byte. |
| `len` | `size_t` | Длина `data` в byte. |
| `secret` | `@XXH_NOESCAPE_const_void` | Секретные данные. |
| `secretSize` | `size_t` | Длина `secret` в byte. |
| `seed` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования.  Эти варианты генерируют хеш-значения, используя: - `seed` для ключей "short" (< `XXH3_MIDSIZE_MAX` = 240 bytes) - `secret` для ключей "large" (>= `XXH3_MIDSIZE_MAX`).  Как правило, это повышает скорость по сравнению с `_withSeed()` или `_withSecret()`. `_withSeed()` , которые генерируют секрет на лету для ключей "large". Это быстро, но может быть заметно для ключей "not so large" (< 1 KB). `_withSecret()`  должен генерировать mask на лету для ключей "small", что требует больше инструкций, чем варианты _withSeed(). Таким образом, вариант _withSecretandSeed сочетает в себе лучшее из обоих миров.  Когда `secret` был сгенерирован с помощью XXH3_generateSecret_fromSeed(), этот вариант дает *точно* те же результаты, что и вариант `_withSeed()`, следовательно, предлагая только чистое преимущество в скорости на входе "large", пропуская необходимость заново генерировать секрет для каждого большого ввода.  Другой сценарий использования — хэшировать секрет с битовым хэш-значением 64, например, с помощью XXH3_64bits(), который затем становится начальным значением, а затем использовать как начальное значение, так и секрет в _withSecretandSeed(). Помимо скорости, дополнительным преимуществом является то, что каждый bit в секрете имеет вероятность 50% поменять местами каждый bit в выходных данных за счет его воздействия на начальное число.  Это не гарантируется при использовании секрета непосредственно в сценариях "small data", поскольку для небольших данных используются только части секрета. |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecretandSeed ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_64bits_withSecretandSeed`](../hash.lm2#L2032):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecretandSeed(input_data input_len input_secret input_secretSize input_seed)
```

**Реализация в заголовке:** [xxhash.h:6489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6489) · [Адаптер LMX: hash.lm2:2005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2005)

Источник: [xxhash.h:1942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1942) · [Адаптер LMX: hash.lm2:2005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2005) · [xxhash.h:1977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1977) · [Адаптер LMX: hash.lm2:2005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2005)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1977 (xxhash_modern: XXH3_64bits_withSecretandSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1977) · [Адаптер LMX: hash.lm2:2005](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2005)


<a id="method-capi_01157d8d3937b2a3"></a>
## `XXH3_64bits_withSeed`

Вычисляет 64-битовый вариант хеша XXH3 `input.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |
| `seed` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSeed ( XXH_NOESCAPE const void * input , size_t length , XXH64_hash_t seed )
```

**Результат:** Вычисленное 64-битное хеш-значение XXH3.

**Форма вызова [`XXH3_64bits_withSeed`](../hash.lm2#L1947):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSeed(input_input input_length input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако, если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

примечание:
семя == 0 дает те же результаты, что и `XXH3_64bits`().

Этот вариант генерирует пользовательский секрет «на лету» на основе секрета по умолчанию, измененного с использованием значения `seed`.

Хотя эта операция выполняется достаточно быстро, учтите, что она не совсем бесплатна.

см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:6483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6483) · [Адаптер LMX: hash.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

Источник: [xxhash.h:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1151) · [Адаптер LMX: hash.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936) · [xxhash.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1175) · [Адаптер LMX: hash.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1175 (xxhash_modern: XXH3_64bits_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1175) · [Адаптер LMX: hash.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)


<a id="method-capi_009908897a03fa16"></a>
## `XXH3_accumulate_512_avx2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

**Тип результата LMX:** `XXH_TARGET_AVX2_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_accumulate_512_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Форма вызова [`XXH3_accumulate_512_avx2`](../hash.lm2#L2306):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx2(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:5142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142) · [Адаптер LMX: hash.lm2:2295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2295)

Источник: [xxhash.h:5142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142) · [Адаптер LMX: hash.lm2:2295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2295)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5142 (xxhash_modern: XXH3_accumulate_512_avx2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5142) · [Адаптер LMX: hash.lm2:2295](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2295)


<a id="method-capi_ff23e62f65cba257"></a>
## `XXH3_accumulate_512_avx512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

**Тип результата LMX:** `XXH_TARGET_AVX512_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_accumulate_512_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Форма вызова [`XXH3_accumulate_512_avx512`](../hash.lm2#L2321):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx512(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:5039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039) · [Адаптер LMX: hash.lm2:2310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2310)

Источник: [xxhash.h:5039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039) · [Адаптер LMX: hash.lm2:2310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2310)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5039 (xxhash_modern: XXH3_accumulate_512_avx512)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5039) · [Адаптер LMX: hash.lm2:2310](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2310)


<a id="method-capi_84074c1a3f10fcbd"></a>
## `XXH3_accumulate_512_lasx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_lasx`](../hash.lm2#L2350):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lasx(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:5822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

Источник: [xxhash.h:5822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5822 (xxhash_modern: XXH3_accumulate_512_lasx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5822) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)


<a id="method-capi_b3990102f9dfc80d"></a>
## `XXH3_accumulate_512_lsx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_lsx`](../hash.lm2#L2359):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lsx(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:5758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

Источник: [xxhash.h:5758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5758 (xxhash_modern: XXH3_accumulate_512_lsx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5758) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)


<a id="method-capi_b90b02e689959003"></a>
## `XXH3_accumulate_512_neon`

Цикл массовой обработки для NEON и WASM SIMD128..

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_neon`](../hash.lm2#L2369):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_neon(input_acc input_input input_secret)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Путь кода NEON на самом деле частично скалярен при работе на AArch64. Это сделано для оптимизации конвейерной обработки и может обеспечить ускорение до 15% в зависимости от CPU, а также устраняет некоторые проблемы с генерацией кода GCC.

см.: XXH3_NEON_LANES для настройки и подробностей об этой оптимизации.

Длинное умножение 32 на 64-bit NEON использует половину вектора целых чисел 32 вместо других платформ, которые маскируют полные векторы 64-bit, поэтому настройка более сложна, чем просто сдвиг вправо.

Дополнительно есть оптимизация для полос 4, сразу отмеченная ниже.

Поскольку, как уже говорилось, наиболее оптимальное количество дорожек для Cortex — это 6, должны быть *три* версии операции накопления, используемые для оставшихся полос 2.

SIMD128 из WASM использует полифил arm_neon.h от SIMDe, поскольку внутренние функции почти идеально перекрываются.

</details>

**Реализация в заголовке:** [xxhash.h:5391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

Источник: [xxhash.h:5366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5366) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340) · [xxhash.h:5391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5391 (xxhash_modern: XXH3_accumulate_512_neon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5391) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)


<a id="method-capi_16f86657219c14ca"></a>
## `XXH3_accumulate_512_rvv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_rvv`](../hash.lm2#L2378):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_rvv(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:5894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

Источник: [xxhash.h:5894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5894 (xxhash_modern: XXH3_accumulate_512_rvv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5894) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)


<a id="method-capi_69c5d7cbfa131357"></a>
## `XXH3_accumulate_512_scalar`

Обрабатывает блок byte данных 64, используя скалярный путь.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_scalar`](../hash.lm2#L2388):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_scalar(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:6073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

Источник: [xxhash.h:6068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6068) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340) · [xxhash.h:6073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6073 (xxhash_modern: XXH3_accumulate_512_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6073) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)


<a id="method-capi_ee446b46233021e8"></a>
## `XXH3_accumulate_512_sse2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

**Тип результата LMX:** `XXH_TARGET_SSE2_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_accumulate_512_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Форма вызова [`XXH3_accumulate_512_sse2`](../hash.lm2#L2336):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sse2(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:5248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248) · [Адаптер LMX: hash.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2325)

Источник: [xxhash.h:5248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248) · [Адаптер LMX: hash.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2325)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5248 (xxhash_modern: XXH3_accumulate_512_sse2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5248) · [Адаптер LMX: hash.lm2:2325](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2325)


<a id="method-capi_486603fd17bff0c3"></a>
## `XXH3_accumulate_512_sve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_sve ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_sve`](../hash.lm2#L2397):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sve(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

Источник: [xxhash.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5648 (xxhash_modern: XXH3_accumulate_512_sve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5648) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)


<a id="method-capi_3316b566f7ea1fc2"></a>
## `XXH3_accumulate_512_vsx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_512_vsx`](../hash.lm2#L2406):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_vsx(input_acc input_input input_secret)
```

**Реализация в заголовке:** [xxhash.h:5578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

Источник: [xxhash.h:5578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5578 (xxhash_modern: XXH3_accumulate_512_vsx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5578) · [Адаптер LMX: hash.lm2:2340](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2340)


<a id="method-capi_fdb288837f209c2b"></a>
## `XXH3_accumulate_sve`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `nbStripes` | `size_t` | Число входных полос по 64 байта для накопления. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_sve ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , size_t nbStripes )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_accumulate_sve`](../hash.lm2#L2538):**

```lm2
hash\xxhash_modern\XXH3_accumulate_sve(input_acc input_input input_secret input_nbStripes)
```

**Реализация в заголовке:** [xxhash.h:5688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688) · [Адаптер LMX: hash.lm2:2526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2526)

Источник: [xxhash.h:5688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688) · [Адаптер LMX: hash.lm2:2526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2526)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5688 (xxhash_modern: XXH3_accumulate_sve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5688) · [Адаптер LMX: hash.lm2:2526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2526)


<a id="method-capi_27070425e19cfa8f"></a>
## `XXH3_combine16`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Входная и выходная 16-байтная область таблицы смешивания для объединения с переданным 128-битным хешем. † |
| `h128` | `XXH128_hash_t` | Двухсловный 128-битный хеш, смешиваемый с целевой областью таблицы. † |

```c
XXH_FORCE_INLINE void XXH3_combine16 ( void * dst , XXH128_hash_t h128 )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_combine16`](../hash.lm2#L2099):**

```lm2
hash\xxhash_modern\XXH3_combine16(input_dst input_h128)
```

**Реализация в заголовке:** [xxhash.h:7451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451) · [Адаптер LMX: hash.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2093)

Источник: [xxhash.h:7451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451) · [Адаптер LMX: hash.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2093)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7451 (xxhash_modern: XXH3_combine16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7451) · [Адаптер LMX: hash.lm2:2093](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2093)


<a id="method-capi_e7984b148d43d0c5"></a>
## `XXH3_consumeStripes`

Обрабатывает большой ввод для XXH3_update() и XXH3_digest_long().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | pointer на дорожки аккумулятора 8 |
| `nbStripesSoFarPtr` | `size_t_ptr_XXH_RESTRICT` | pointer входа/выхода на количество оставшихся полос в блоке* |
| `nbStripesPerBlock` | `size_t` | Количество полос в блоке |
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | pointer ввода |
| `nbStripes` | `size_t` | Количество полос для обработки |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Секретный pointer |
| `secretLimit` | `size_t` | offset последнего блока в `secret` |
| `f_acc` | `XXH3_f_accumulate` | pointer на реализацию XXH3_accumulate |
| `f_scramble` | `XXH3_f_scrambleAcc` | pointer на реализацию XXH3_scrambleAcc |

**Тип результата LMX:** `const: @xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH3_consumeStripes ( xxh_u64 * XXH_RESTRICT acc , size_t * XXH_RESTRICT nbStripesSoFarPtr , size_t nbStripesPerBlock , const xxh_u8 * XXH_RESTRICT input , size_t nbStripes , const xxh_u8 * XXH_RESTRICT secret , size_t secretLimit , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Результат:** pointer за концом `input` после обработки

**Форма вызова [`XXH3_consumeStripes`](../hash.lm2#L2589):**

```lm2
hash\xxhash_modern\XXH3_consumeStripes(input_acc input_nbStripesSoFarPtr input_nbStripesPerBlock input_input input_nbStripes input_secret input_secretLimit input_f_acc input_f_scramble)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В отличие от XXH3_hashLong_internal_loop(), он может обрабатывать данные, перекрывающие блок.

</details>

**Реализация в заголовке:** [xxhash.h:6697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697) · [Адаптер LMX: hash.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2566)

Источник: [xxhash.h:6679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6679) · [Адаптер LMX: hash.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2566) · [xxhash.h:6697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697) · [Адаптер LMX: hash.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2566)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6697 (xxhash_modern: XXH3_consumeStripes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6697) · [Адаптер LMX: hash.lm2:2566](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2566)


<a id="method-capi_4653973ef0bd52e4"></a>
## `XXH3_copyState`

Копирует один `XXH3_state_t` в другой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst_state` | `@XXH_NOESCAPE_XXH3_state_t` | Состояние, в которое необходимо скопировать. |
| `src_state` | `@XXH_NOESCAPE_const_XXH3_state_t` | Штат, из которого осуществляется копирование. |

```c
XXH_PUBLIC_API void XXH3_copyState ( XXH_NOESCAPE XXH3_state_t * dst_state , XXH_NOESCAPE const XXH3_state_t * src_state )
```

**Нативный результат:** `void`.

**Форма вызова [`XXH3_copyState`](../hash.lm2#L1728):**

```lm2
hash\xxhash_modern\XXH3_copyState(input_dst_state input_src_state)
```

<details>
<summary>Подробности из документации библиотеки</summary>

dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

предварительно:

</details>

**Реализация в заголовке:** [xxhash.h:6603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6603) · [Адаптер LMX: hash.lm2:1721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1721)

Источник: [xxhash.h:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1240) · [Адаптер LMX: hash.lm2:1721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1721) · [xxhash.h:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1248) · [Адаптер LMX: hash.lm2:1721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1721)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1248 (xxhash_modern: XXH3_copyState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1248) · [Адаптер LMX: hash.lm2:1721](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1721)


<a id="method-capi_1a9533d99101ec50"></a>
## `XXH3_createState`

### Аргументы

Без аргументов.

**Тип результата LMX:** `@XXH_MALLOCF_XXH3_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH3_state_t * XXH3_createState ( void )
```

**Нативный результат:** `XXH_MALLOCF XXH3_state_t *`.

**Форма вызова [`XXH3_createState`](../hash.lm2#L2655):**

```lm2
hash\xxhash_modern\XXH3_createState()
```

**Реализация в заголовке:** [xxhash.h:6575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6575) · [Адаптер LMX: hash.lm2:2650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650)

Источник: [xxhash.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1237) · [Адаптер LMX: hash.lm2:2650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1237 (xxhash_modern: XXH3_createState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1237) · [Адаптер LMX: hash.lm2:2650](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2650)


<a id="method-capi_3a591be4f0b84629"></a>
## `XXH3_digest_long`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `@XXH64_hash_t` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `state` | `const: @XXH3_state_t` | Состояние потокового XXH3 с накопителями, буфером входа, общим числом байтов и выбором таблицы смешивания. † |
| `secret` | `const: @uchar` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_digest_long ( XXH64_hash_t * acc , const XXH3_state_t * state , const unsigned char * secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_digest_long`](../hash.lm2#L1682):**

```lm2
hash\xxhash_modern\XXH3_digest_long(input_acc input_state input_secret)
```

**Реализация в заголовке:** [xxhash.h:6840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840) · [Адаптер LMX: hash.lm2:1672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1672)

Источник: [xxhash.h:6840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840) · [Адаптер LMX: hash.lm2:1672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1672)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6840 (xxhash_modern: XXH3_digest_long)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6840) · [Адаптер LMX: hash.lm2:1672](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1672)


<a id="method-capi_06463f115aee73fc"></a>
## `XXH3_freeState`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH3_state_t` | pointer на `XXH3_state_t`, выделенный с помощью `XXH3_createState`(). |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_freeState ( XXH3_state_t * statePtr )
```

**Нативный результат:** `XXH_errorcode`.

**Форма вызова [`XXH3_freeState`](../hash.lm2#L2687):**

```lm2
hash\xxhash_modern\XXH3_freeState(input_statePtr)
```

**Реализация в заголовке:** [xxhash.h:6595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6595) · [Адаптер LMX: hash.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2682)

Источник: [xxhash.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1238) · [Адаптер LMX: hash.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2682) · [xxhash.h:6587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6587) · [Адаптер LMX: hash.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2682)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1238 (xxhash_modern: XXH3_freeState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1238) · [Адаптер LMX: hash.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2682)


<a id="method-capi_8cc758caf46133f6"></a>
## `XXH3_generateSecret`

Получите секрет с высокой энтропией из любого пользовательского контента с именем customSeed.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secretBuffer` | `@XXH_NOESCAPE_void` | Записываемый buffer для производных секретных данных с высокой энтропией. |
| `secretSize` | `size_t` | Размер secretBuffer в byte.  Должно быть >= XXH3_SECRET_SIZE_MIN. |
| `customSeed` | `@XXH_NOESCAPE_const_void` | Пользовательский контент. |
| `customSeedSize` | `size_t` | Размер customSeed в byte. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_generateSecret ( XXH_NOESCAPE void * secretBuffer , size_t secretSize , XXH_NOESCAPE const void * customSeed , size_t customSeedSize )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

Сгенерированный секрет можно использовать в сочетании с function `*_withSecret()`.
Варианты `_withSecret()` полезны для обеспечения более высокого уровня защиты, чем битовое начальное число 64, поскольку внешнему субъекту становится намного сложнее угадать, как повлиять на логику вычислений.

function принимает на вход пользовательское начальное число любой длины и любого содержания и извлекает из него высокоэнтропийный секрет длиной `secretSize` в уже выделенный buffer `secretBuffer.`.

Сгенерированный секрет затем можно использовать с любым вариантом `*_withSecret()`.
function `XXH3_128bits_withSecret`(), `XXH3_64bits_withSecret`(),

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

**Форма вызова [`XXH3_generateSecret`](../hash.lm2#L2088):**

```lm2
hash\xxhash_modern\XXH3_generateSecret(input_secretBuffer input_secretSize input_customSeed input_customSeedSize)
```

<a id="worked-capi_8cc758caf46133f6"></a>
**Пример на LMX · `XXH3_generateSecret`**

Соберём входные данные для `XXH3_generateSecret` в одном описании метода.

```lm2
ReadXXH3GenerateSecret:
    @hash\xxhash_modern\XXH_NOESCAPE_void: secretBuffer
    size_t: secretSize
    @hash\xxhash_modern\XXH_NOESCAPE_const_void: customSeed
    size_t: customSeedSize
    return: hash\xxhash_modern\XXH_errorcode
    run:
        return: hash\xxhash_modern\XXH3_generateSecret(secretBuffer secretSize customSeed customSeedSize)
```

При вызове `run` получим значение типа `XXH_errorcode`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

XXH3_128bits_reset_withSecret() и `XXH3_64bits_reset_withSecret`() являются частью этого списка. Все они принимают parameter `secret`, который должен быть достаточно большим по соображениям реализации (>= `XXH3_SECRET_SIZE_MIN`)
_and_  имеет очень высокую энтропию (состоит из byte случайного вида).
Эти условия могут быть высокой планкой, поэтому для обеспечения надлежащего качества можно использовать `XXH3_generateSecret`().

customSeed может быть чем угодно. Он может иметь любой размер, даже маленький, а его содержимое может быть каким угодно, даже исходниками "poor entropy" типа связки нулей. Тем не менее, полученный `secret` будет обладать всеми необходимыми качествами.

предварительно:
- `secretSize` должно быть >= `XXH3_SECRET_SIZE_MIN`
- Когда `customSeedSize` > 0,  подает NULL как customSeed, это неопределенное поведение.

Пример кода:

</details>

**Реализация в заголовке:** [xxhash.h:7459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7459) · [Адаптер LMX: hash.lm2:2069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069)

Источник: [xxhash.h:1837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1837) · [Адаптер LMX: hash.lm2:2069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069) · [xxhash.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1895) · [Адаптер LMX: hash.lm2:2069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1895 (xxhash_modern: XXH3_generateSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1895) · [Адаптер LMX: hash.lm2:2069](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2069)


<a id="method-capi_5022c866a9fdd82d"></a>
## `XXH3_generateSecret_fromSeed`

Создайте тот же секрет, что и варианты _withSeed().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `secretBuffer` | `@XXH_NOESCAPE_void` | Записываемый buffer размером `XXH3_SECRET_DEFAULT_SIZE` byte. |
| `seed` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования.  Сгенерированный секрет можно использовать в сочетании с вариантами `*_withSecret()` и `_withSecretandSeed()`.  Пример хэш-class C++ `std::string`: |

```c
XXH_PUBLIC_API void XXH3_generateSecret_fromSeed ( XXH_NOESCAPE void * secretBuffer , XXH64_hash_t seed )
```

**Нативный результат:** `void`.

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

**Форма вызова [`XXH3_generateSecret_fromSeed`](../hash.lm2#L2064):**

```lm2
hash\xxhash_modern\XXH3_generateSecret_fromSeed(input_secretBuffer input_seed)
```

**Реализация в заголовке:** [xxhash.h:7504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7504) · [Адаптер LMX: hash.lm2:2056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2056)

Источник: [xxhash.h:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1897) · [Адаптер LMX: hash.lm2:2056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2056) · [xxhash.h:1935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1935) · [Адаптер LMX: hash.lm2:2056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2056)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1935 (xxhash_modern: XXH3_generateSecret_fromSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1935) · [Адаптер LMX: hash.lm2:2056](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2056)


<a id="method-capi_02d8281e49532d2b"></a>
## `XXH3_hashLong_128b_default`

Для производительности важно, чтобы XXH3_hashLong() не был встроенным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed64` | `XXH64_hash_t` | Аргумент совместимости, игнорируемый этим вариантом, который использует встроенную таблицу смешивания. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Аргумент совместимости, игнорируемый этим вариантом, который использует встроенную таблицу смешивания. † |
| `secretLen` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_hashLong_128b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

**Нативный результат:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_default`](../hash.lm2#L1293):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_default(input_input input_len input_seed64 input_secret input_secretLen)
```

**Реализация в заголовке:** [xxhash.h:7208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208) · [Адаптер LMX: hash.lm2:1278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1278)

Источник: [xxhash.h:7204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7204) · [Адаптер LMX: hash.lm2:1278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1278) · [xxhash.h:7208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208) · [Адаптер LMX: hash.lm2:1278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1278)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7208 (xxhash_modern: XXH3_hashLong_128b_default)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7208) · [Адаптер LMX: hash.lm2:1278](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1278)


<a id="method-capi_fcd11e7c70ed856a"></a>
## `XXH3_hashLong_128b_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretSize` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `f_acc` | `XXH3_f_accumulate` | Выбранная скалярная либо векторная реализация накопления входных полос. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Выбранная реализация перемешивания элементов накопителя между блоками. † |

**Тип результата LMX:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_internal ( const void * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_internal`](../hash.lm2#L1419):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

**Реализация в заголовке:** [xxhash.h:7189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189) · [Адаптер LMX: hash.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1403)

Источник: [xxhash.h:7189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189) · [Адаптер LMX: hash.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1403)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7189 (xxhash_modern: XXH3_hashLong_128b_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7189) · [Адаптер LMX: hash.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1403)


<a id="method-capi_7f263453e6c959d1"></a>
## `XXH3_hashLong_128b_withSecret`

Для производительности важно передать compiler `secretLen` (когда он статический), чтобы он мог правильно оптимизировать векторизованный цикл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed64` | `XXH64_hash_t` | Начальное значение для совместимости, игнорируемое этим вариантом с пользовательской таблицей смешивания. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretLen` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |

**Тип результата LMX:** `XXH128_hash_t`.

```c
XXH3_WITH_SECRET_INLINE XXH128_hash_t XXH3_hashLong_128b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

**Нативный результат:** `XXH3_WITH_SECRET_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_withSecret`](../hash.lm2#L1274):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Когда размер секрета неизвестен или на GCC 12 , где смесь NO_INLINE и FORCE_INLINE ломается -Ог, это XXH_NO_INLINE.

</details>

**Реализация в заголовке:** [xxhash.h:7225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225) · [Адаптер LMX: hash.lm2:1258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1258)

Источник: [xxhash.h:7217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7217) · [Адаптер LMX: hash.lm2:1258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1258) · [xxhash.h:7225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225) · [Адаптер LMX: hash.lm2:1258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1258)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7225 (xxhash_modern: XXH3_hashLong_128b_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7225) · [Адаптер LMX: hash.lm2:1258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1258)


<a id="method-capi_3fb5303517e81f0f"></a>
## `XXH3_hashLong_128b_withSeed`

Для производительности важно, чтобы XXH3_hashLong не был встроенным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed64` | `XXH64_hash_t` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Аргумент совместимости, игнорируемый потому, что этот вариант получает таблицу смешивания из начального значения. † |
| `secretLen` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |

**Тип результата LMX:** `XXH128_hash_t`.

```c
XXH_NO_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

**Нативный результат:** `XXH_NO_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_withSeed`](../hash.lm2#L1523):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input_input input_len input_seed64 input_secret input_secretLen)
```

**Реализация в заголовке:** [xxhash.h:7256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256) · [Адаптер LMX: hash.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1508)

Источник: [xxhash.h:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7252) · [Адаптер LMX: hash.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1508) · [xxhash.h:7256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256) · [Адаптер LMX: hash.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1508)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7256 (xxhash_modern: XXH3_hashLong_128b_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7256) · [Адаптер LMX: hash.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1508)


<a id="method-capi_4ea75fb72662fd0d"></a>
## `XXH3_hashLong_128b_withSeed_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed64` | `XXH64_hash_t` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |
| `f_acc` | `XXH3_f_accumulate` | Выбранная скалярная либо векторная реализация накопления входных полос. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Выбранная реализация перемешивания элементов накопителя между блоками. † |
| `f_initSec` | `XXH3_f_initCustomSecret` | Выбранная реализация получения пользовательской таблицы смешивания из начального значения. † |

**Тип результата LMX:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Форма вызова [`XXH3_hashLong_128b_withSeed_internal`](../hash.lm2#L1253):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input_input input_len input_seed64 input_f_acc input_f_scramble input_f_initSec)
```

**Реализация в заголовке:** [xxhash.h:7235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235) · [Адаптер LMX: hash.lm2:1238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1238)

Источник: [xxhash.h:7235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235) · [Адаптер LMX: hash.lm2:1238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1238)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7235 (xxhash_modern: XXH3_hashLong_128b_withSeed_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7235) · [Адаптер LMX: hash.lm2:1238](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1238)


<a id="method-capi_0846ae7fdf1b4dcf"></a>
## `XXH3_hashLong_64b_default`

С точки зрения производительности предпочтительно, чтобы XXH3_hashLong не был встроенным, поскольку это приводит к уменьшению размера function для небольших данных и упрощению кэширования инструкций. Обратите внимание, что внутри этой function no_inline мы встраиваем внутренний цикл и предоставляем статически определенный секретный размер, позволяющий оптимизировать векторный цикл.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed64` | `XXH64_hash_t` | Аргумент совместимости, игнорируемый этим вариантом, который использует встроенную таблицу смешивания. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Аргумент совместимости, игнорируемый этим вариантом, который использует встроенную таблицу смешивания. † |
| `secretLen` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_hashLong_64b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

**Нативный результат:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_default`](../hash.lm2#L1358):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_default(input_input input_len input_seed64 input_secret input_secretLen)
```

**Реализация в заголовке:** [xxhash.h:6389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389) · [Адаптер LMX: hash.lm2:1341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1341)

Источник: [xxhash.h:6382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6382) · [Адаптер LMX: hash.lm2:1341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1341) · [xxhash.h:6389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389) · [Адаптер LMX: hash.lm2:1341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1341)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6389 (xxhash_modern: XXH3_hashLong_64b_default)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6389) · [Адаптер LMX: hash.lm2:1341](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1341)


<a id="method-capi_19518f19c39acde7"></a>
## `XXH3_hashLong_64b_internal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretSize` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `f_acc` | `XXH3_f_accumulate` | Выбранная скалярная либо векторная реализация накопления входных полос. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Выбранная реализация перемешивания элементов накопителя между блоками. † |

**Тип результата LMX:** `XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_internal ( const void * XXH_RESTRICT input , size_t len , const void * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_internal`](../hash.lm2#L1398):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

**Реализация в заголовке:** [xxhash.h:6352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352) · [Адаптер LMX: hash.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1382)

Источник: [xxhash.h:6352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352) · [Адаптер LMX: hash.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1382)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6352 (xxhash_modern: XXH3_hashLong_64b_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6352) · [Адаптер LMX: hash.lm2:1382](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1382)


<a id="method-capi_76e4fd68840a20c2"></a>
## `XXH3_hashLong_64b_withSecret`

Для производительности важно передавать размер секрета (когда он статический), чтобы compiler мог правильно оптимизировать векторизованный цикл. Это существенно влияет на производительность ключей "medium" (<1 KB)  при использовании набора инструкций AVX. Когда размер секрета неизвестен или на GCC 12 , где сочетание NO_INLINE и FORCE_INLINE нарушается - да, это XXH_NO_INLINE.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed64` | `XXH64_hash_t` | Начальное значение для совместимости, игнорируемое этим вариантом с пользовательской таблицей смешивания. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretLen` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |

**Тип результата LMX:** `XXH64_hash_t`.

```c
XXH3_WITH_SECRET_INLINE XXH64_hash_t XXH3_hashLong_64b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

**Нативный результат:** `XXH3_WITH_SECRET_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_withSecret`](../hash.lm2#L1337):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
```

**Реализация в заголовке:** [xxhash.h:6375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375) · [Адаптер LMX: hash.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1319)

Источник: [xxhash.h:6367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6367) · [Адаптер LMX: hash.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1319) · [xxhash.h:6375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375) · [Адаптер LMX: hash.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1319)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6375 (xxhash_modern: XXH3_hashLong_64b_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6375) · [Адаптер LMX: hash.lm2:1319](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1319)


<a id="method-capi_4dde472568b38433"></a>
## `XXH3_hashLong_64b_withSeed`

Для производительности важно, чтобы XXH3_hashLong не был встроенным.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Аргумент совместимости, игнорируемый потому, что этот вариант получает таблицу смешивания из начального значения. † |
| `secretLen` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |

**Тип результата LMX:** `XXH64_hash_t`.

```c
XXH_NO_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

**Нативный результат:** `XXH_NO_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_withSeed`](../hash.lm2#L1377):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input_input input_len input_seed input_secret input_secretLen)
```

**Реализация в заголовке:** [xxhash.h:6431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431) · [Адаптер LMX: hash.lm2:1362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1362)

Источник: [xxhash.h:6427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6427) · [Адаптер LMX: hash.lm2:1362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1362) · [xxhash.h:6431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431) · [Адаптер LMX: hash.lm2:1362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1362)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6431 (xxhash_modern: XXH3_hashLong_64b_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6431) · [Адаптер LMX: hash.lm2:1362](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1362)


<a id="method-capi_7f1d4dd4cfe24ed5"></a>
## `XXH3_hashLong_64b_withSeed_internal`

Создайте собственный ключ на основе изменения XXH3_kSecret по умолчанию с начальным значением, а затем используйте этот ключ для хеширования в длинном режиме.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |
| `f_acc` | `XXH3_f_accumulate` | Выбранная скалярная либо векторная реализация накопления входных полос. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Выбранная реализация перемешивания элементов накопителя между блоками. † |
| `f_initSec` | `XXH3_f_initCustomSecret` | Выбранная реализация получения пользовательской таблицы смешивания из начального значения. † |

**Тип результата LMX:** `XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed_internal ( const void * input , size_t len , XXH64_hash_t seed , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Форма вызова [`XXH3_hashLong_64b_withSeed_internal`](../hash.lm2#L1482):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input_input input_len input_seed input_f_acc input_f_scramble input_f_initSec)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Эта операция выполняется достаточно быстро, но, тем не менее, требует немного времени.
Старайтесь избегать этого, когда это возможно (обычно, когда семя == 0).

Для производительности важно, чтобы XXH3_hashLong не был встроенным. Не знаю почему (может быть, cache-память?), но разница большая и легко измеримая.

</details>

**Реализация в заголовке:** [xxhash.h:6408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408) · [Адаптер LMX: hash.lm2:1465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1465)

Источник: [xxhash.h:6396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6396) · [Адаптер LMX: hash.lm2:1465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1465) · [xxhash.h:6408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408) · [Адаптер LMX: hash.lm2:1465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1465)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6408 (xxhash_modern: XXH3_hashLong_64b_withSeed_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6408) · [Адаптер LMX: hash.lm2:1465](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1465)


<a id="method-capi_524586ba69016a24"></a>
## `XXH3_hashLong_internal_loop`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretSize` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `f_acc` | `XXH3_f_accumulate` | Выбранная скалярная либо векторная реализация накопления входных полос. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Выбранная реализация перемешивания элементов накопителя между блоками. † |

```c
XXH_FORCE_INLINE void XXH3_hashLong_internal_loop ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_hashLong_internal_loop`](../hash.lm2#L2561):**

```lm2
hash\xxhash_modern\XXH3_hashLong_internal_loop(input_acc input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

**Реализация в заголовке:** [xxhash.h:6272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272) · [Адаптер LMX: hash.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2543)

Источник: [xxhash.h:6272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272) · [Адаптер LMX: hash.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2543)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6272 (xxhash_modern: XXH3_hashLong_internal_loop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6272) · [Адаптер LMX: hash.lm2:2543](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2543)


<a id="method-capi_2c812dbc84f99651"></a>
## `XXH3_initCustomSecret_avx2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Буфер для полученных из начального значения байтов таблицы смешивания XXH3. † |
| `seed64` | `xxh_u64` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |

**Тип результата LMX:** `XXH_TARGET_AVX2_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_initCustomSecret_avx2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Форма вызова [`XXH3_initCustomSecret_avx2`](../hash.lm2#L2451):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx2(input_customSecret input_seed64)
```

**Реализация в заголовке:** [xxhash.h:5205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205) · [Адаптер LMX: hash.lm2:2444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2444)

Источник: [xxhash.h:5205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205) · [Адаптер LMX: hash.lm2:2444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2444)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5205 (xxhash_modern: XXH3_initCustomSecret_avx2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5205) · [Адаптер LMX: hash.lm2:2444](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2444)


<a id="method-capi_1033cd4bc5d1d922"></a>
## `XXH3_initCustomSecret_avx512`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Буфер для полученных из начального значения байтов таблицы смешивания XXH3. † |
| `seed64` | `xxh_u64` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |

**Тип результата LMX:** `XXH_TARGET_AVX512_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_initCustomSecret_avx512 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Форма вызова [`XXH3_initCustomSecret_avx512`](../hash.lm2#L2462):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx512(input_customSecret input_seed64)
```

**Реализация в заголовке:** [xxhash.h:5112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112) · [Адаптер LMX: hash.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2455)

Источник: [xxhash.h:5112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112) · [Адаптер LMX: hash.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2455)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5112 (xxhash_modern: XXH3_initCustomSecret_avx512)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5112) · [Адаптер LMX: hash.lm2:2455](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2455)


<a id="method-capi_77b97ff98d564099"></a>
## `XXH3_initCustomSecret_rvv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Буфер для полученных из начального значения байтов таблицы смешивания XXH3. † |
| `seed64` | `xxh_u64` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |

```c
XXH_FORCE_INLINE void XXH3_initCustomSecret_rvv ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_initCustomSecret_rvv`](../hash.lm2#L2483):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_rvv(input_customSecret input_seed64)
```

**Реализация в заголовке:** [xxhash.h:5969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969) · [Адаптер LMX: hash.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

Источник: [xxhash.h:5969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969) · [Адаптер LMX: hash.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5969 (xxhash_modern: XXH3_initCustomSecret_rvv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5969) · [Адаптер LMX: hash.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)


<a id="method-capi_44822593dd8f2a21"></a>
## `XXH3_initCustomSecret_scalar`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Буфер для полученных из начального значения байтов таблицы смешивания XXH3. † |
| `seed64` | `xxh_u64` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |

```c
XXH_FORCE_INLINE void XXH3_initCustomSecret_scalar ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_initCustomSecret_scalar`](../hash.lm2#L2489):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_scalar(input_customSecret input_seed64)
```

**Реализация в заголовке:** [xxhash.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131) · [Адаптер LMX: hash.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

Источник: [xxhash.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131) · [Адаптер LMX: hash.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6131 (xxhash_modern: XXH3_initCustomSecret_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6131) · [Адаптер LMX: hash.lm2:2477](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2477)


<a id="method-capi_ff8234e5a59128ac"></a>
## `XXH3_initCustomSecret_sse2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Буфер для полученных из начального значения байтов таблицы смешивания XXH3. † |
| `seed64` | `xxh_u64` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |

**Тип результата LMX:** `XXH_TARGET_SSE2_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_initCustomSecret_sse2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Форма вызова [`XXH3_initCustomSecret_sse2`](../hash.lm2#L2473):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_sse2(input_customSecret input_seed64)
```

**Реализация в заголовке:** [xxhash.h:5312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312) · [Адаптер LMX: hash.lm2:2466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2466)

Источник: [xxhash.h:5312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312) · [Адаптер LMX: hash.lm2:2466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2466)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5312 (xxhash_modern: XXH3_initCustomSecret_sse2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5312) · [Адаптер LMX: hash.lm2:2466](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2466)


<a id="method-capi_7dd0123d5a75a41e"></a>
## `XXH3_len_0to16_128b`

Допущение: размер `secret` >= XXH3_SECRET_SIZE_MIN.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_0to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_0to16_128b`](../hash.lm2#L2127):**

```lm2
hash\xxhash_modern\XXH3_len_0to16_128b(input_input input_len input_secret input_seed)
```

**Реализация в заголовке:** [xxhash.h:7045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

Источник: [xxhash.h:7041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7041) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115) · [xxhash.h:7045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7045 (xxhash_modern: XXH3_len_0to16_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7045) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)


<a id="method-capi_1bb641face33291c"></a>
## `XXH3_len_0to16_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_0to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_0to16_64b`](../hash.lm2#L2169):**

```lm2
hash\xxhash_modern\XXH3_len_0to16_64b(input_input input_len input_secret input_seed)
```

**Реализация в заголовке:** [xxhash.h:4741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

Источник: [xxhash.h:4741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4741 (xxhash_modern: XXH3_len_0to16_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4741) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)


<a id="method-capi_ee8fec7c4c35458e"></a>
## `XXH3_len_129to240_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretSize` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_len_129to240_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_129to240_128b`](../hash.lm2#L1574):**

```lm2
hash\xxhash_modern\XXH3_len_129to240_128b(input_input input_len input_secret input_secretSize input_seed)
```

**Реализация в заголовке:** [xxhash.h:7120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120) · [Адаптер LMX: hash.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

Источник: [xxhash.h:7120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120) · [Адаптер LMX: hash.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7120 (xxhash_modern: XXH3_len_129to240_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7120) · [Адаптер LMX: hash.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)


<a id="method-capi_83f58f6ceabf9915"></a>
## `XXH3_len_129to240_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretSize` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_len_129to240_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_129to240_64b`](../hash.lm2#L1602):**

```lm2
hash\xxhash_modern\XXH3_len_129to240_64b(input_input input_len input_secret input_secretSize input_seed)
```

**Реализация в заголовке:** [xxhash.h:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876) · [Адаптер LMX: hash.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

Источник: [xxhash.h:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876) · [Адаптер LMX: hash.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4876 (xxhash_modern: XXH3_len_129to240_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4876) · [Адаптер LMX: hash.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)


<a id="method-capi_14073a38494508fb"></a>
## `XXH3_len_17to128_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretSize` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_17to128_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_17to128_128b`](../hash.lm2#L1584):**

```lm2
hash\xxhash_modern\XXH3_len_17to128_128b(input_input input_len input_secret input_secretSize input_seed)
```

**Реализация в заголовке:** [xxhash.h:7076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076) · [Адаптер LMX: hash.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

Источник: [xxhash.h:7076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076) · [Адаптер LMX: hash.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:7076 (xxhash_modern: XXH3_len_17to128_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-7076) · [Адаптер LMX: hash.lm2:1560](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1560)


<a id="method-capi_678646b6106d5e10"></a>
## `XXH3_len_17to128_64b`

Для ключей среднего диапазона XXH3 использует вариант Mum-hash.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `secretSize` | `size_t` | Длина или размер данных, на которые ссылается `secret`. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_17to128_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_17to128_64b`](../hash.lm2#L1613):**

```lm2
hash\xxhash_modern\XXH3_len_17to128_64b(input_input input_len input_secret input_secretSize input_seed)
```

**Реализация в заголовке:** [xxhash.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840) · [Адаптер LMX: hash.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

Источник: [xxhash.h:4838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4838) · [Адаптер LMX: hash.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588) · [xxhash.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840) · [Адаптер LMX: hash.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4840 (xxhash_modern: XXH3_len_17to128_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4840) · [Адаптер LMX: hash.lm2:1588](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1588)


<a id="method-capi_88193e53ee1f0912"></a>
## `XXH3_len_1to3_128b`

======================================= XXH3 128 bits (также известный как вариант XXH128) ========================================== XXH3 с bit 128 имеет лучшее смешивание и прочность, чем вариант с bit 64, даже не считая значительно большего размер вывода.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_1to3_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_1to3_128b`](../hash.lm2#L2138):**

```lm2
hash\xxhash_modern\XXH3_len_1to3_128b(input_input input_len input_secret input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Например, предпринимаются дополнительные шаги для уменьшения коллизий, зависящих от начального числа, во входных данных 17-240 byte (см. XXH3_mix16B и XXH128_mix32B). Обратите внимание, что эти шаги только смягчают, но не устраняют проблему: см. DISCLAIMER над XXH3_mix16B(), чтобы узнать о случаях, когда проблема решается.

Эта сила, естественно, достигается за счет некоторой скорости, особенно на коротких дистанциях. Обратите внимание, что более длинные хэши работают примерно так же быстро, как битовая версия 64, поскольку в ней используется лишь небольшая модификация битового цикла 64.

XXH128 также больше ориентирован на битовые машины 64. Для хэша _128-bit_ на bit 32 это по-прежнему очень быстро (обычно он очищает XXH64).

</details>

**Реализация в заголовке:** [xxhash.h:6914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

Источник: [xxhash.h:6894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6894) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115) · [xxhash.h:6914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6914 (xxhash_modern: XXH3_len_1to3_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6914) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)


<a id="method-capi_cde1f4dee991ba72"></a>
## `XXH3_len_1to3_64b`

При очень коротких длинах входных данных недостаточно, чтобы полностью скрыть секреты или использовать весь секрет.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_1to3_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_1to3_64b`](../hash.lm2#L2178):**

```lm2
hash\xxhash_modern\XXH3_len_1to3_64b(input_input input_len input_secret input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Кроме того, мы можем выполнить лишь ограниченное количество микширований, прежде чем это существенно повлияет на производительность.

Поэтому мы используем разные разделы секрета и всегда смешиваем два секретных образца с XOR. Это не должно влиять на производительность вариантов без семян или withSeed, поскольку все _should_ постоянно сворачивается современными compiler.

Смешение XOR скрывает отдельные части секрета и увеличивает энтропию.

Это добавляет дополнительный уровень прочности для пользовательских секретов.

</details>

**Реализация в заголовке:** [xxhash.h:4686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

Источник: [xxhash.h:4669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4669) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158) · [xxhash.h:4686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4686 (xxhash_modern: XXH3_len_1to3_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4686) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)


<a id="method-capi_437281d0da59dca0"></a>
## `XXH3_len_4to8_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_4to8_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_4to8_128b`](../hash.lm2#L2146):**

```lm2
hash\xxhash_modern\XXH3_len_4to8_128b(input_input input_len input_secret input_seed)
```

**Реализация в заголовке:** [xxhash.h:6943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

Источник: [xxhash.h:6943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6943 (xxhash_modern: XXH3_len_4to8_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6943) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)


<a id="method-capi_561892d5a185d67b"></a>
## `XXH3_len_4to8_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_4to8_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_4to8_64b`](../hash.lm2#L2186):**

```lm2
hash\xxhash_modern\XXH3_len_4to8_64b(input_input input_len input_secret input_seed)
```

**Реализация в заголовке:** [xxhash.h:4708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

Источник: [xxhash.h:4708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4708 (xxhash_modern: XXH3_len_4to8_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4708) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)


<a id="method-capi_70ecacebdba8189f"></a>
## `XXH3_len_9to16_128b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_9to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Форма вызова [`XXH3_len_9to16_128b`](../hash.lm2#L2154):**

```lm2
hash\xxhash_modern\XXH3_len_9to16_128b(input_input input_len input_secret input_seed)
```

**Реализация в заголовке:** [xxhash.h:6970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

Источник: [xxhash.h:6970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6970 (xxhash_modern: XXH3_len_9to16_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6970) · [Адаптер LMX: hash.lm2:2115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2115)


<a id="method-capi_5c48a76a328d1805"></a>
## `XXH3_len_9to16_64b`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `secret` | `const: @xxh_u8` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed` | `XXH64_hash_t` | Начальное значение, примешиваемое к вычислению хеша. † |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_9to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Форма вызова [`XXH3_len_9to16_64b`](../hash.lm2#L2194):**

```lm2
hash\xxhash_modern\XXH3_len_9to16_64b(input_input input_len input_secret input_seed)
```

**Реализация в заголовке:** [xxhash.h:4724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

Источник: [xxhash.h:4724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4724 (xxhash_modern: XXH3_len_9to16_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4724) · [Адаптер LMX: hash.lm2:2158](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2158)


<a id="method-capi_0c5cf4aec90544bc"></a>
## `XXH3_mix16B`

DISCLAIMER: путь кода среднего размера, построенный на XXH3_mix16B() (длины от 17 до 240), имеет известные проблемы с коллизиями. XXH3 — это некриптографический хеш: устойчивость к коллизиям не является одной из его гарантий, а начальное число (или пользовательский секрет) только делает преднамеренные коллизии *усложняющими*, но не является границей безопасности. Тем не менее, эти недостатки документированы здесь, чтобы пользователи, полагающиеся на начальное значение низкой вероятности столкновения для каждой пары, знали, чего ожидать.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `seed64` | `xxh_u64` | 64-битное начальное значение, выбирающее исходные величины смешивания хеша. † |

**Тип результата LMX:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH3_mix16B ( const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , xxh_u64 seed64 )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH3_mix16B`](../hash.lm2#L1555):**

```lm2
hash\xxhash_modern\XXH3_mix16B(input_input input_secret input_seed64)
```

<details>
<summary>Подробности из документации библиотеки</summary>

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

</details>

**Реализация в заголовке:** [xxhash.h:4806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806) · [Адаптер LMX: hash.lm2:1541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1541)

Источник: [xxhash.h:4751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4751) · [Адаптер LMX: hash.lm2:1541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1541) · [xxhash.h:4806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806) · [Адаптер LMX: hash.lm2:1541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1541)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4806 (xxhash_modern: XXH3_mix16B)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4806) · [Адаптер LMX: hash.lm2:1541](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1541)


<a id="method-capi_c77c83efa63e8677"></a>
## `XXH3_mix2Accs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `const_xxh_u64_ptr_XXH_RESTRICT` | Пара элементов накопителя, объединяемая с байтами таблицы смешивания. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

**Тип результата LMX:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH3_mix2Accs ( const xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH3_mix2Accs`](../hash.lm2#L1536):**

```lm2
hash\xxhash_modern\XXH3_mix2Accs(input_acc input_secret)
```

**Реализация в заголовке:** [xxhash.h:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305) · [Адаптер LMX: hash.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1528)

Источник: [xxhash.h:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305) · [Адаптер LMX: hash.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1528)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6305 (xxhash_modern: XXH3_mix2Accs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6305) · [Адаптер LMX: hash.lm2:1528](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1528)


<a id="method-capi_6448734258aaab42"></a>
## `XXH3_scalarRound`

Скалярный раунд для `XXH3_accumulate_512_scalar`().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `input` | `void_const_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `secret` | `void_const_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `lane` | `size_t` | Индекс элемента накопителя, начиная с нуля, обрабатываемого этим скалярным раундом. † |

```c
XXH_FORCE_INLINE void XXH3_scalarRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT input , void const * XXH_RESTRICT secret , size_t lane )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_scalarRound`](../hash.lm2#L2439):**

```lm2
hash\xxhash_modern\XXH3_scalarRound(input_acc input_input input_secret input_lane)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это извлекается в отдельную function, поскольку путь NEON использует комбинацию NEON и скаляра.

</details>

**Реализация в заголовке:** [xxhash.h:6050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6050) · [Адаптер LMX: hash.lm2:2426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2426)

Источник: [xxhash.h:6042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6042) · [Адаптер LMX: hash.lm2:2426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2426) · [xxhash.h:5359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5359) · [Адаптер LMX: hash.lm2:2426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2426)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5359 (xxhash_modern: XXH3_scalarRound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5359) · [Адаптер LMX: hash.lm2:2426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2426)


<a id="method-capi_98ac6c434c155476"></a>
## `XXH3_scalarScrambleRound`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `void_const_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |
| `lane` | `size_t` | Индекс элемента накопителя, начиная с нуля, обрабатываемого этим скалярным раундом. † |

```c
XXH_FORCE_INLINE void XXH3_scalarScrambleRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT secret , size_t lane )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_scalarScrambleRound`](../hash.lm2#L2421):**

```lm2
hash\xxhash_modern\XXH3_scalarScrambleRound(input_acc input_secret input_lane)
```

**Реализация в заголовке:** [xxhash.h:6099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6099) · [Адаптер LMX: hash.lm2:2411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2411)

Источник: [xxhash.h:5363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5363) · [Адаптер LMX: hash.lm2:2411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2411)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5363 (xxhash_modern: XXH3_scalarScrambleRound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5363) · [Адаптер LMX: hash.lm2:2411](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2411)


<a id="method-capi_de4f1a92b1b8b1e1"></a>
## `XXH3_scrambleAcc_avx2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_scrambleAcc_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Форма вызова `XXH3_scrambleAcc_avx2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [xxhash.h:5177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-210)

Источник: [xxhash.h:5177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-210)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5177 (xxhash_modern: XXH3_scrambleAcc_avx2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5177) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-210)


<a id="method-capi_b727f5634931d72b"></a>
## `XXH3_scrambleAcc_avx512`

XXH3_scrambleAcc: шифрует аккумуляторы для улучшения смешивания.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_scrambleAcc_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Форма вызова `XXH3_scrambleAcc_avx512`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

<details>
<summary>Подробности из документации библиотеки</summary>

Умножение не идеально, как объяснил Google в HighwayHash:

// Умножение смешивает/перемешивает byte 0-7  результата bit 64 в // различной степени. В порядке убывания качества byte // 3 4 2 5 1 6 0 7  имеют качество 228 224 164 160 100 96 36 32.
// Как и ожидалось, верхние и нижние byte намного хуже.

Источник: https://github.com/google/highwayhash/blob/0aaf66b/highwayhash/hh_avx2.h#L291

Поскольку наш алгоритм использует псевдослучайный секрет для добавления некоторой дисперсии в смесь, нам не нужно (или мы не хотим) смешивать так часто или так часто, как это делает HighwayHash.

Это не так сложно, как XXH3_accumulate, но все равно написано в SIMD, чтобы избежать извлечения.

Эту подпрограмму используют как XXH3_64bits, так и XXH3_128bits.

</details>

**Реализация в заголовке:** [xxhash.h:5089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5089) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-211)

Источник: [xxhash.h:5067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5067) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-211) · [xxhash.h:5089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5089) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-211)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5089 (xxhash_modern: XXH3_scrambleAcc_avx512)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5089) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-211)


<a id="method-capi_e30849b89f0144a5"></a>
## `XXH3_scrambleAcc_lasx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_lasx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [xxhash.h:5856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-212)

Источник: [xxhash.h:5856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-212)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5856 (xxhash_modern: XXH3_scrambleAcc_lasx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5856) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-212)


<a id="method-capi_1680c2be9980631b"></a>
## `XXH3_scrambleAcc_lsx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_lsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [xxhash.h:5792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-213)

Источник: [xxhash.h:5792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-213)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5792 (xxhash_modern: XXH3_scrambleAcc_lsx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5792) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-213)


<a id="method-capi_b880b90303149929"></a>
## `XXH3_scrambleAcc_neon`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void XXH3_scrambleAcc_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_neon`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [xxhash.h:5519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-214)

Источник: [xxhash.h:5519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-214)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5519 (xxhash_modern: XXH3_scrambleAcc_neon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5519) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-214)


<a id="method-capi_97f4f147cc069c63"></a>
## `XXH3_scrambleAcc_rvv`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void XXH3_scrambleAcc_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_rvv`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [xxhash.h:5939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-215)

Источник: [xxhash.h:5939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-215)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5939 (xxhash_modern: XXH3_scrambleAcc_rvv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5939) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-215)


<a id="method-capi_31f0167e709bb7ef"></a>
## `XXH3_scrambleAcc_scalar`

Перемешивает аккумуляторы после прочтения большого фрагмента.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE void XXH3_scrambleAcc_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH3_scrambleAcc_scalar`](../hash.lm2#L2290):**

```lm2
hash\xxhash_modern\XXH3_scrambleAcc_scalar(input_acc input_secret)
```

**Реализация в заголовке:** [xxhash.h:6122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122) · [Адаптер LMX: hash.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2281)

Источник: [xxhash.h:6117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6117) · [Адаптер LMX: hash.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2281) · [xxhash.h:6122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122) · [Адаптер LMX: hash.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2281)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6122 (xxhash_modern: XXH3_scrambleAcc_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6122) · [Адаптер LMX: hash.lm2:2281](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2281)


<a id="method-capi_d523b2b61a48315e"></a>
## `XXH3_scrambleAcc_sse2`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_scrambleAcc_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Форма вызова `XXH3_scrambleAcc_sse2`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [xxhash.h:5284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-217)

Источник: [xxhash.h:5284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-217)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5284 (xxhash_modern: XXH3_scrambleAcc_sse2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5284) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-217)


<a id="method-capi_6cebb4ceafdbe727"></a>
## `XXH3_scrambleAcc_vsx`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | Входной и выходной массив 64-битных элементов накопителя хеша для смешивания полос либо итоговой свёртки. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Байты некриптографической таблицы смешивания, объединяемые со входом для изменения хеша. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void`.

**Форма вызова `XXH3_scrambleAcc_vsx`:** Не удалось разрешить извлечённое исходное объявление; Результат: составное объявление C необходимо уточнить по исходникам

**Реализация в заголовке:** [xxhash.h:5614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-218)

Источник: [xxhash.h:5614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-218)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:5614 (xxhash_modern: XXH3_scrambleAcc_vsx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-5614) · [Описание LMX: text_hash_extra_xxhash_modern.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=ru#line-218)


<a id="method-capi_7e40c7143c800e01"></a>
## `XXH3_update`

Эта function принимает f_acc и f_scramble в качестве function pointer, что позволяет реализовать несколько вариантов с разными этапами ускорения и скремблирования. Это особенно полезно для реализации нескольких вариантов векторов с разными внутренними function.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `XXH3_state_t_ptr_XXH_RESTRICT_const` | Состояние потокового XXH3 с накопителями, буфером входа, общим числом байтов и выбором таблицы смешивания. † |
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `f_acc` | `XXH3_f_accumulate` | Выбранная скалярная либо векторная реализация накопления входных полос. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Выбранная реализация перемешивания элементов накопителя между блоками. † |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_FORCE_INLINE XXH_errorcode XXH3_update ( XXH3_state_t * XXH_RESTRICT const state , const xxh_u8 * XXH_RESTRICT input , size_t len , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_errorcode`.

**Форма вызова [`XXH3_update`](../hash.lm2#L1233):**

```lm2
hash\xxhash_modern\XXH3_update(input_state input_input input_len input_f_acc input_f_scramble)
```

**Реализация в заголовке:** [xxhash.h:6742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742) · [Адаптер LMX: hash.lm2:1216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1216)

Источник: [xxhash.h:6737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6737) · [Адаптер LMX: hash.lm2:1216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1216) · [xxhash.h:6742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742) · [Адаптер LMX: hash.lm2:1216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1216)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6742 (xxhash_modern: XXH3_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6742) · [Адаптер LMX: hash.lm2:1216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1216)


<a id="method-capi_91f925b5ad5e4c93"></a>
## `XXH3_update_regular`

Эту процедуру используют как XXH3_64bits_update, так и XXH3_128bits_update.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `state` | `@XXH_NOESCAPE_XXH3_state_t` | Состояние потокового XXH3 с накопителями, буфером входа, общим числом байтов и выбором таблицы смешивания. † |
| `input` | `@XXH_NOESCAPE_const_void` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_NO_INLINE XXH_errorcode XXH3_update_regular ( XXH_NOESCAPE XXH3_state_t * state , XXH_NOESCAPE const void * input , size_t len )
```

**Нативный результат:** `XXH_NO_INLINE XXH_errorcode`.

**Форма вызова [`XXH3_update_regular`](../hash.lm2#L1796):**

```lm2
hash\xxhash_modern\XXH3_update_regular(input_state input_input input_len)
```

**Реализация в заголовке:** [xxhash.h:6825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825) · [Адаптер LMX: hash.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1785)

Источник: [xxhash.h:6821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6821) · [Адаптер LMX: hash.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1785) · [xxhash.h:6825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825) · [Адаптер LMX: hash.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1785)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6825 (xxhash_modern: XXH3_update_regular)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6825) · [Адаптер LMX: hash.lm2:1785](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1785)


<a id="method-capi_9414e22b0fb42608"></a>
## `XXH64`

Вычисляет битовый хэш 64 для `input` с помощью xxHash64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |
| `seed` | `XXH64_hash_t` | Битовое начальное значение 64 для предсказуемого изменения вывода хеша. |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64 ( XXH_NOESCAPE const void * input , size_t length , XXH64_hash_t seed )
```

**Результат:** Вычисленное значение 64-bit xxHash64.

**Форма вызова [`XXH64`](../hash.lm2#L1956):**

```lm2
hash\xxhash_modern\XXH64(input_input input_length input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

см. пример: `single_shot_example` "Single Shot Example" .

</details>

**Реализация в заголовке:** [xxhash.h:3705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3705) · [Адаптер LMX: hash.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

Источник: [xxhash.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-893) · [Адаптер LMX: hash.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936) · [xxhash.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-909) · [Адаптер LMX: hash.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:909 (xxhash_modern: XXH64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-909) · [Адаптер LMX: hash.lm2:1936](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1936)


<a id="method-capi_500862020779b3c2"></a>
## `XXH64_canonicalFromHash`

Преобразует `XXH64_hash_t` в `XXH64_canonical_t` с прямым порядком байтов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@XXH_NOESCAPE_XXH64_canonical_t` | pointer `XXH64_canonical_t`, который необходимо сохранить. |
| `hash` | `XXH64_hash_t` | `XXH64_hash_t`, который необходимо преобразовать. |

```c
XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH_NOESCAPE XXH64_canonical_t * dst , XXH64_hash_t hash )
```

**Нативный результат:** `void`.

**Форма вызова [`XXH64_canonicalFromHash`](../hash.lm2#L1836):**

```lm2
hash\xxhash_modern\XXH64_canonicalFromHash(input_dst input_hash)
```

<details>
<summary>Подробности из документации библиотеки</summary>

dst не должен быть `NULL`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

</details>

**Реализация в заголовке:** [xxhash.h:3819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3819) · [Адаптер LMX: hash.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1829)

Источник: [xxhash.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1022) · [Адаптер LMX: hash.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1829) · [xxhash.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1033) · [Адаптер LMX: hash.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1829)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1033 (xxhash_modern: XXH64_canonicalFromHash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1033) · [Адаптер LMX: hash.lm2:1829](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1829)


<a id="method-capi_6eb37a2d22285302"></a>
## `XXH64_consumeLong`

Потребляет блок данных для XXH64().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | Входные и выходные элементы накопителя, обновляемые при обработке длинных входных блоков. † |
| `input` | `xxh_u8_const_ptr_XXH_RESTRICT` | Входные данные, используемые операцией. † |
| `len` | `size_t` | Длина входной области в байтах. † |
| `align` | `XXH_alignment` | Признак соответствия входного адреса требованиям выравнивания машинной загрузки. † |

**Тип результата LMX:** `const: @xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH64_consumeLong ( xxh_u64 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

**Результат:** конечный pointer ввода.

**Форма вызова [`XXH64_consumeLong`](../hash.lm2#L2608):**

```lm2
hash\xxhash_modern\XXH64_consumeLong(input_acc input_input input_len input_align)
```

**Реализация в заголовке:** [xxhash.h:3564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564) · [Адаптер LMX: hash.lm2:2594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2594)

Источник: [xxhash.h:3557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3557) · [Адаптер LMX: hash.lm2:2594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2594) · [xxhash.h:3564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564) · [Адаптер LMX: hash.lm2:2594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2594)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3564 (xxhash_modern: XXH64_consumeLong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3564) · [Адаптер LMX: hash.lm2:2594](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2594)


<a id="method-capi_f50f353f7d790d74"></a>
## `XXH64_copyState`

Копирует один `XXH64_state_t` в другой.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst_state` | `@XXH_NOESCAPE_XXH64_state_t` | Состояние, в которое необходимо скопировать. |
| `src_state` | `const: @XXH64_state_t` | Штат, из которого осуществляется копирование. |

```c
XXH_PUBLIC_API void XXH64_copyState ( XXH_NOESCAPE XXH64_state_t * dst_state , const XXH64_state_t * src_state )
```

**Нативный результат:** `void`.

**Форма вызова [`XXH64_copyState`](../hash.lm2#L1878):**

```lm2
hash\xxhash_modern\XXH64_copyState(input_dst_state input_src_state)
```

<details>
<summary>Подробности из документации библиотеки</summary>

dst_state и `src_state` не должны быть `NULL` и не должны перекрываться.

предварительно:

</details>

**Реализация в заголовке:** [xxhash.h:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3739) · [Адаптер LMX: hash.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1871)

Источник: [xxhash.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-946) · [Адаптер LMX: hash.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1871) · [xxhash.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-954) · [Адаптер LMX: hash.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1871)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:954 (xxhash_modern: XXH64_copyState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-954) · [Адаптер LMX: hash.lm2:1871](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1871)


<a id="method-capi_ad37dd8a3a733aff"></a>
## `XXH64_createState`

Выделяет `XXH64_state_t`.

### Аргументы

Без аргументов.

**Тип результата LMX:** `@XXH_MALLOCF_XXH64_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH64_state_t * XXH64_createState ( void )
```

**Результат:** Выделенный pointer `XXH64_state_t` в случае успеха.
`NULL` при сбое.

**Форма вызова [`XXH64_createState`](../hash.lm2#L2665):**

```lm2
hash\xxhash_modern\XXH64_createState()
```

<a id="worked-capi_ad37dd8a3a733aff"></a>
**Пример на LMX · `XXH64_createState`**

Сохраним адрес, возвращённый `XXH64_createState`, и проверим его перед обращением к данным.

```lm2
@hash\xxhash_modern\XXH_MALLOCF_XXH64_state_t: address := hash\xxhash_modern\XXH64_createState()
int: hasAddress := address != 0
```

Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: необходимо освободить с помощью XXH64_freeState().

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3727) · [Адаптер LMX: hash.lm2:2658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2658)

Источник: [xxhash.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-921) · [Адаптер LMX: hash.lm2:2658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2658) · [xxhash.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-931) · [Адаптер LMX: hash.lm2:2658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2658)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:931 (xxhash_modern: XXH64_createState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-931) · [Адаптер LMX: hash.lm2:2658](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2658)


<a id="method-capi_0dc543cb77af2d6b"></a>
## `XXH64_digest`

Возвращает вычисленное значение хеш-функции из `XXH64_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH64_state_t` | Структура состояния, на основе которой вычисляется хэш. |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_digest ( XXH_NOESCAPE const XXH64_state_t * statePtr )
```

**Результат:** Вычисленное значение 64-bit xxHash64 из этого состояния.

**Форма вызова [`XXH64_digest`](../hash.lm2#L2777):**

```lm2
hash\xxhash_modern\XXH64_digest(input_statePtr)
```

<a id="worked-capi_0dc543cb77af2d6b"></a>
**Пример на LMX · `XXH64_digest`**

Соберём входные данные для `XXH64_digest` в одном описании метода.

```lm2
ReadXXH64Digest:
    @hash\xxhash_modern\XXH_NOESCAPE_const_XXH64_state_t: statePtr
    return: hash\xxhash_modern\XXH_PUREF_XXH64_hash_t
    run:
        return: hash\xxhash_modern\XXH64_digest(statePtr)
```

При вызове `run` получим значение типа `XXH_PUREF_XXH64_hash_t`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
примечание:
Вызов XXH64_digest() не повлияет на `statePtr`, поэтому вы можете обновить, переварить и обновить снова.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3800) · [Адаптер LMX: hash.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2770)

Источник: [xxhash.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-997) · [Адаптер LMX: hash.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2770) · [xxhash.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1013) · [Адаптер LMX: hash.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2770)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1013 (xxhash_modern: XXH64_digest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1013) · [Адаптер LMX: hash.lm2:2770](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2770)

<a id="scenario-xxhash-stream-snapshot"></a>
**Снять промежуточный хеш и продолжить поток**

Подадим в XXH64 сначала «first-», снимем промежуточный хеш и добавим «second». Состояние создаётся один раз, seed равен 42.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/hash.lm2"

XxhashStreamSnapshot:
    return: int
    run:
        []char: first := "first-"
        []char: second := "second"
        []char: whole := "first-second"
        @hash\xxhash_modern\XXH64_state_t: state := hash\XXH64_createState()
        if: state = 0
            return: 1
        int: failed := hash\XXH64_reset(state 42) != 0
        if: failed = 0
            failed := hash\XXH64_update(state @first[0] 6) != 0
        if: failed = 0
            failed := hash\XXH64_digest(state) != hash\XXH64(@first[0] 6 42)
        if: failed = 0
            failed := hash\XXH64_update(state @second[0] 6) != 0
        if: failed = 0
            failed := hash\XXH64_digest(state) != hash\XXH64(@whole[0] 12 42)
        if: hash\XXH64_freeState(state) != 0 || failed != 0
            return: 1
        Standard\puts("xxhash-stream-snapshot: ok")
        return: 0
```

Промежуточный хеш соответствует префиксу, а окончательный — всему сообщению. Операция digest не сбрасывает накопленное состояние.

[Прототип C99](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.c&lang=ru&ref=main#line-1) · [Пример LMX](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.lm3&lang=ru&ref=main#line-1)


<a id="method-capi_d215c06bd00a4190"></a>
## `XXH64_endian_align`

Реализация `XXH64`().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `input` | `const: @xxh_u8` | , len ,seed Передается непосредственно из `XXH64`(). |
| `len` | `size_t` | Передаётся напрямую из `XXH64`(): argument 2 исходной группы `input, len, seed`. |
| `seed` | `xxh_u64` | Передаётся напрямую из `XXH64`(): argument 3 исходной группы `input, len, seed`. |
| `align` | `XXH_alignment` | Выровнен ли `input`. |

**Тип результата LMX:** `XXH_PUREF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_endian_align ( const xxh_u8 * input , size_t len , xxh_u64 seed , XXH_alignment align )
```

**Результат:** Рассчитанный хэш.

**Форма вызова [`XXH64_endian_align`](../hash.lm2#L2229):**

```lm2
hash\xxhash_modern\XXH64_endian_align(input_input input_len input_seed input_align)
```

**Реализация в заголовке:** [xxhash.h:3682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682) · [Адаптер LMX: hash.lm2:2216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216)

Источник: [xxhash.h:3673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3673) · [Адаптер LMX: hash.lm2:2216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216) · [xxhash.h:3682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682) · [Адаптер LMX: hash.lm2:2216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216) · [xxhash.h:3677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3677) · [Адаптер LMX: hash.lm2:2216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3682 (xxhash_modern: XXH64_endian_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3682) · [Адаптер LMX: hash.lm2:2216](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2216)


<a id="method-capi_6466829dba2afc95"></a>
## `XXH64_finalize`

Обрабатывает последние 0-31 byte `ptr.`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `hash` | `xxh_u64` | Хэш для завершения. |
| `ptr` | `const: @xxh_u8` | pointer на оставшийся ввод. |
| `len` | `size_t` | Оставшаяся длина по модулю 32. |
| `align` | `XXH_alignment` | Выровнен ли `ptr`. |

**Тип результата LMX:** `XXH_STATIC_XXH_PUREF_xxh_u64`.

```c
XXH_STATIC XXH_PUREF xxh_u64 XXH64_finalize ( xxh_u64 hash , const xxh_u8 * ptr , size_t len , XXH_alignment align )
```

**Результат:** Окончательный хеш

**Форма вызова [`XXH64_finalize`](../hash.lm2#L2626):**

```lm2
hash\xxhash_modern\XXH64_finalize(input_hash input_ptr input_len input_align)
```

<details>
<summary>Подробности из документации библиотеки</summary>

На входе может остаться до 31 byte.
На этом заключительном этапе они будут обработаны, чтобы гарантировать, что все входные byte присутствуют в окончательном миксе.

см.: XXH32_finalize().

</details>

**Реализация в заголовке:** [xxhash.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638) · [Адаптер LMX: hash.lm2:2613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2613)

Источник: [xxhash.h:3622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3622) · [Адаптер LMX: hash.lm2:2613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2613) · [xxhash.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638) · [Адаптер LMX: hash.lm2:2613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2613)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3638 (xxhash_modern: XXH64_finalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3638) · [Адаптер LMX: hash.lm2:2613](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2613)


<a id="method-capi_c6cd13b317a9dea6"></a>
## `XXH64_freeState`

Освобождает `XXH64_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH64_state_t` | pointer на `XXH64_state_t`, выделенный с помощью `XXH64_createState`(). |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )
```

**Результат:** `XXH_OK`.

**Форма вызова [`XXH64_freeState`](../hash.lm2#L2699):**

```lm2
hash\xxhash_modern\XXH64_freeState(input_statePtr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

примечание: `statePtr` должен быть выделен с помощью XXH64_createState().

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3732) · [Адаптер LMX: hash.lm2:2692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2692)

Источник: [xxhash.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-933) · [Адаптер LMX: hash.lm2:2692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2692) · [xxhash.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-944) · [Адаптер LMX: hash.lm2:2692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2692)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:944 (xxhash_modern: XXH64_freeState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-944) · [Адаптер LMX: hash.lm2:2692](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2692)


<a id="method-capi_bb994af40cae9290"></a>
## `XXH64_hashFromCanonical`

Преобразует `XXH64_canonical_t` в собственный `XXH64_hash_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@XXH_NOESCAPE_const_XXH64_canonical_t` | `XXH64_canonical_t` для конвертации. |

**Тип результата LMX:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_hashFromCanonical ( XXH_NOESCAPE const XXH64_canonical_t * src )
```

**Результат:** Преобразованный хеш.

**Форма вызова [`XXH64_hashFromCanonical`](../hash.lm2#L2765):**

```lm2
hash\xxhash_modern\XXH64_hashFromCanonical(input_src)
```

<details>
<summary>Подробности из документации библиотеки</summary>

src не должен быть `NULL`.

предварительно:
см.: `canonical_representation_example` "Canonical Representation Example"

</details>

**Реализация в заголовке:** [xxhash.h:3827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3827) · [Адаптер LMX: hash.lm2:2758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2758)

Источник: [xxhash.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1035) · [Адаптер LMX: hash.lm2:2758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2758) · [xxhash.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1047) · [Адаптер LMX: hash.lm2:2758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2758)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:1047 (xxhash_modern: XXH64_hashFromCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-1047) · [Адаптер LMX: hash.lm2:2758](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2758)


<a id="method-capi_7ed2d2c8ea97a947"></a>
## `XXH64_initAccs`

Устанавливает начальное состояние аккумулятора для XXH64().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `@xxh_u64` | Выходной массив для инициализированных элементов накопителя хеша. † |
| `seed` | `xxh_u64` | Начальное значение, примешиваемое к вычислению хеша. † |

```c
XXH_FORCE_INLINE void XXH64_initAccs ( xxh_u64 * acc , xxh_u64 seed )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH64_initAccs`](../hash.lm2#L2253):**

```lm2
hash\xxhash_modern\XXH64_initAccs(input_acc input_seed)
```

**Реализация в заголовке:** [xxhash.h:3548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548) · [Адаптер LMX: hash.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2246)

Источник: [xxhash.h:3543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3543) · [Адаптер LMX: hash.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2246) · [xxhash.h:3548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548) · [Адаптер LMX: hash.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2246)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3548 (xxhash_modern: XXH64_initAccs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3548) · [Адаптер LMX: hash.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2246)


<a id="method-capi_b2d79ba51ae27877"></a>
## `XXH64_mergeAccs`

Объединяет дорожки аккумулятора для XXH64().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `const: @xxh_u64` | Входные элементы накопителя, сворачиваемые в итоговое объединённое состояние хеша. † |

**Тип результата LMX:** `XXH_PUREF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_mergeAccs ( const xxh_u64 * acc )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_PUREF xxh_u64`.

**Форма вызова [`XXH64_mergeAccs`](../hash.lm2#L2837):**

```lm2
hash\xxhash_modern\XXH64_mergeAccs(input_acc)
```

**Реализация в заголовке:** [xxhash.h:3600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600) · [Адаптер LMX: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2831)

Источник: [xxhash.h:3595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3595) · [Адаптер LMX: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2831) · [xxhash.h:3600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600) · [Адаптер LMX: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2831)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3600 (xxhash_modern: XXH64_mergeAccs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3600) · [Адаптер LMX: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2831)


<a id="method-capi_e70bc7022925e138"></a>
## `XXH64_reset`

Сбрасывает `XXH64_state_t`, чтобы начать новый хэш.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH64_state_t` | Структура состояния для сброса. |
| `seed` | `XXH64_hash_t` | Начальное значение 64 для предсказуемого изменения результата хеширования. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_reset ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH64_hash_t seed )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH64_reset`](../hash.lm2#L1850):**

```lm2
hash\xxhash_modern\XXH64_reset(input_statePtr input_seed)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
Примечание. Эта function сбрасывает и устанавливает состояние. Вызовите его перед `XXH64_update`().

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3745) · [Адаптер LMX: hash.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1841)

Источник: [xxhash.h:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-956) · [Адаптер LMX: hash.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1841) · [xxhash.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-972) · [Адаптер LMX: hash.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1841)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:972 (xxhash_modern: XXH64_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-972) · [Адаптер LMX: hash.lm2:1841](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1841)


<a id="method-capi_33d0039e2448633a"></a>
## `XXH64_update`

Потребляет блок от `input` до `XXH64_state_t`.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH64_state_t` | Структура состояния, которую необходимо обновить. |
| `input` | `@XXH_NOESCAPE_const_void` | Блок данных, подлежащий хешированию, размером не менее `length` byte. |
| `length` | `size_t` | Длина `input` в byte. |

**Тип результата LMX:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_update ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

**Результат:** `XXH_OK` об успехе.
`XXH_ERROR` при сбое.

**Форма вызова [`XXH64_update`](../hash.lm2#L1866):**

```lm2
hash\xxhash_modern\XXH64_update(input_statePtr input_input input_length)
```

<details>
<summary>Подробности из документации библиотеки</summary>

statePtr не должен быть `NULL`.

предварительно:
предварительно:
memory между `input` и `input` + `length`  должна быть допустимой, читаемой и непрерывной. Однако если `length` — это `0`, `input` , может быть `NULL`. В C++ это также должно быть *TriviallyCopyable*.

Примечание. Вызовите это для постепенного использования блоков данных.

см.: `streaming_example` "Streaming Example"

</details>

**Реализация в заголовке:** [xxhash.h:3755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3755) · [Адаптер LMX: hash.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1855)

Источник: [xxhash.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-974) · [Адаптер LMX: hash.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1855) · [xxhash.h:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-995) · [Адаптер LMX: hash.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1855)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:995 (xxhash_modern: XXH64_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-995) · [Адаптер LMX: hash.lm2:1855](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1855)


<a id="method-capi_fc3a42549028395c"></a>
## `XXH_mult32to64`

Вычисляет длинное умножение 32 на 64-bit.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `xxh_u64` | , y Числа, которые нужно умножить |
| `y` | `xxh_u64` | Перемножаемые числа: argument 2 исходной группы `x, y`. |

**Тип результата LMX:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_mult32to64 ( xxh_u64 x , xxh_u64 y )
```

**Результат:** 64-битовое произведение младших bit 32 `x` и `y.`

**Форма вызова [`XXH_mult32to64`](../hash.lm2#L2975):**

```lm2
hash\xxhash_modern\XXH_mult32to64(input_x input_y)
```

<a id="worked-capi_fc3a42549028395c"></a>
**Пример на LMX · `XXH_mult32to64`**

Соберём входные данные для `XXH_mult32to64` в одном описании метода.

```lm2
ReadXXHMult32to64:
    hash\xxhash_modern\xxh_u64: x
    hash\xxhash_modern\xxh_u64: y
    return: hash\xxhash_modern\xxh_u64
    run:
        return: hash\xxhash_modern\XXH_mult32to64(x y)
```

При вызове `run` получим значение типа `xxh_u64`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Реализовано в виде макроса.

Обертывает `__emulu` на MSVC x86, потому что он имеет тенденцию вызывать `__allmul`, когда в этом нет необходимости (но в любом случае это не обязательно, речь идет об инструкциях 7 для выполнения умножения 64x64...). Поскольку мы знаем, что _always_ выдаст `MULL`, мы используем его вместо обычного method.

Если вы компилируете для таких платформ, как Thumb-1, и у вас нет лучшего варианта, вы также можете написать здесь свою собственную длинную процедуру умножения.

</details>

**Реализация в заголовке:** [xxhash.h:4450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450) · [Адаптер LMX: hash.lm2:2966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966)

Источник: [xxhash.h:4433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4433) · [Адаптер LMX: hash.lm2:2966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966) · [xxhash.h:4450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450) · [Адаптер LMX: hash.lm2:2966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966) · [xxhash.h:4446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4446) · [Адаптер LMX: hash.lm2:2966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4450 (xxhash_modern: XXH_mult32to64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4450) · [Адаптер LMX: hash.lm2:2966](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2966)


<a id="method-capi_afa73e02fa14ab14"></a>
## `XXH_mult32to64_add64`

В XXH3_scalarRound(), GCC  и Clang есть аналогичная проблема с кодогенерацией, когда они выдают лишнюю mask и полное умножение-сложение 64-bit (MADD X-форма).

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `lhs` | `xxh_u64` | Целочисленный операнд, младшие 32 бита которого участвуют в произведении. † |
| `rhs` | `xxh_u64` | Целочисленный операнд, младшие 32 бита которого участвуют в произведении. † |
| `acc` | `xxh_u64` | 64-битное слагаемое для объединения с произведением двух 32-битных чисел. † |

**Тип результата LMX:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_mult32to64_add64 ( xxh_u64 lhs , xxh_u64 rhs , xxh_u64 acc )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH_mult32to64_add64`](../hash.lm2#L2962):**

```lm2
hash\xxhash_modern\XXH_mult32to64_add64(input_lhs input_rhs input_acc)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Хотя это может показаться не таким уж большим, поскольку AArch64 представляет собой 64-битную архитектуру, только большие проекты Cortex имеют полный 64-битный множитель.

На маленьких ядрах используется меньший множитель 32, а полные множители 64 расширяются до 2-3  в микрокоде. Это имеет серьезный штраф в виде циклов задержки до 4 и циклов остановки 2 в конвейере умножения.

К счастью, AArch64 по-прежнему предоставляет длинное сложение умножения 32 (UMADDL), которое не имеет этого недостатка и автоматически выполняет mask.

</details>

**Реализация в заголовке — варианты исходников:** [xxhash.h:6027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [Адаптер LMX: hash.lm2:2951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951) · [xxhash.h:6036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6036) · [Адаптер LMX: hash.lm2:2951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951)

Источник: [xxhash.h:6012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6012) · [Адаптер LMX: hash.lm2:2951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951) · [xxhash.h:6027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [Адаптер LMX: hash.lm2:2951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:6027 (xxhash_modern: XXH_mult32to64_add64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-6027) · [Адаптер LMX: hash.lm2:2951](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2951)


<a id="method-capi_07fa92b2f3cf2af4"></a>
## `XXH_readBE32`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memPtr` | `const: @` | Входной адрес байтов целого фиксированной разрядности для загрузки в заданном порядке байтов. † |

**Тип результата LMX:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readBE32 ( const void * memPtr )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u32`.

**Форма вызова [`XXH_readBE32`](../hash.lm2#L1121):**

```lm2
hash\xxhash_modern\XXH_readBE32(input_memPtr)
```

**Реализация в заголовке — варианты исходников:** [xxhash.h:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116) · [xxhash.h:2886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2886) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

Источник: [xxhash.h:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2871 (xxhash_modern: XXH_readBE32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2871) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)


<a id="method-capi_2f5aee7c7a1cd1de"></a>
## `XXH_readBE64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memPtr` | `const: @` | Входной адрес байтов целого фиксированной разрядности для загрузки в заданном порядке байтов. † |

**Тип результата LMX:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readBE64 ( const void * memPtr )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH_readBE64`](../hash.lm2#L1136):**

```lm2
hash\xxhash_modern\XXH_readBE64(input_memPtr)
```

**Реализация в заголовке — варианты исходников:** [xxhash.h:3436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131) · [xxhash.h:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3455) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

Источник: [xxhash.h:3436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3436 (xxhash_modern: XXH_readBE64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3436) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)


<a id="method-capi_5e1ac1ea1e2590ef"></a>
## `XXH_readLE32`

XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memPtr` | `const: @` | Входной адрес байтов целого фиксированной разрядности для загрузки в заданном порядке байтов. † |

**Тип результата LMX:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32 ( const void * memPtr )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u32`.

**Форма вызова [`XXH_readLE32`](../hash.lm2#L1127):**

```lm2
hash\xxhash_modern\XXH_readLE32(input_memPtr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это идеально подходит для старых compiler, которые не встраивают memcpy.

</details>

**Реализация в заголовке — варианты исходников:** [xxhash.h:2862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116) · [xxhash.h:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2881) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

Источник: [xxhash.h:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2855) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116) · [xxhash.h:2862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2862 (xxhash_modern: XXH_readLE32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2862) · [Адаптер LMX: hash.lm2:1116](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1116)


<a id="method-capi_804afe076de25b07"></a>
## `XXH_readLE32_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const: @` | Входной адрес байтов целого фиксированной разрядности для загрузки в заданном порядке байтов. † |
| `align` | `XXH_alignment` | Признак соответствия входного адреса требованиям выравнивания машинной загрузки. † |

**Тип результата LMX:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32_align ( const void * ptr , XXH_alignment align )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u32`.

**Форма вызова [`XXH_readLE32_align`](../hash.lm2#L1432):**

```lm2
hash\xxhash_modern\XXH_readLE32_align(input_ptr input_align)
```

**Реализация в заголовке:** [xxhash.h:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893) · [Адаптер LMX: hash.lm2:1424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1424)

Источник: [xxhash.h:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893) · [Адаптер LMX: hash.lm2:1424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1424)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:2893 (xxhash_modern: XXH_readLE32_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2893) · [Адаптер LMX: hash.lm2:1424](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1424)


<a id="method-capi_fe72815877933aa8"></a>
## `XXH_readLE64`

XXH_FORCE_MEMORY_ACCESS==3  — это загрузка со сдвигом байтов, не зависящая от порядка байтов.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `memPtr` | `const: @` | Входной адрес байтов целого фиксированной разрядности для загрузки в заданном порядке байтов. † |

**Тип результата LMX:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64 ( const void * memPtr )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH_readLE64`](../hash.lm2#L1142):**

```lm2
hash\xxhash_modern\XXH_readLE64(input_memPtr)
```

**Реализация в заголовке — варианты исходников:** [xxhash.h:3423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131) · [xxhash.h:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3450) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

Источник: [xxhash.h:3420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3420) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131) · [xxhash.h:3423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3423 (xxhash_modern: XXH_readLE64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3423) · [Адаптер LMX: hash.lm2:1131](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1131)


<a id="method-capi_2f93d7b29162ead5"></a>
## `XXH_readLE64_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const: @` | Входной адрес байтов целого фиксированной разрядности для загрузки в заданном порядке байтов. † |
| `align` | `XXH_alignment` | Признак соответствия входного адреса требованиям выравнивания машинной загрузки. † |

**Тип результата LMX:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64_align ( const void * ptr , XXH_alignment align )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64`.

**Форма вызова [`XXH_readLE64_align`](../hash.lm2#L1444):**

```lm2
hash\xxhash_modern\XXH_readLE64_align(input_ptr input_align)
```

**Реализация в заголовке:** [xxhash.h:3462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462) · [Адаптер LMX: hash.lm2:1436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1436)

Источник: [xxhash.h:3462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462) · [Адаптер LMX: hash.lm2:1436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1436)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:3462 (xxhash_modern: XXH_readLE64_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-3462) · [Адаптер LMX: hash.lm2:1436](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1436)


<a id="method-capi_15cbd2784a41bcd1"></a>
## `XXH_vec_loadu`

Выполняет невыровненную векторную загрузку и меняет местами ее byte с прямым порядком byte.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const: @` | Адрес входной памяти, из которой загружаются элементы вектора. † |

**Тип результата LMX:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_loadu ( const void * ptr )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64x2`.

**Форма вызова [`XXH_vec_loadu`](../hash.lm2#L1162):**

```lm2
hash\xxhash_modern\XXH_vec_loadu(input_ptr)
```

**Реализация в заголовке:** [xxhash.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321) · [Адаптер LMX: hash.lm2:1156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1156)

Источник: [xxhash.h:4318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4318) · [Адаптер LMX: hash.lm2:1156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1156) · [xxhash.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321) · [Адаптер LMX: hash.lm2:1156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1156)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4321 (xxhash_modern: XXH_vec_loadu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4321) · [Адаптер LMX: hash.lm2:1156](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1156)


<a id="method-capi_cc39d506f9a17030"></a>
## `XXH_vec_mule`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `xxh_u32x4` | Входной вектор с чётными либо нечётными 32-битными элементами, выбранными этим умножением. † |
| `b` | `xxh_u32x4` | Входной вектор с чётными либо нечётными 32-битными элементами, выбранными этим умножением. † |

**Тип результата LMX:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mule ( xxh_u32x4 a , xxh_u32x4 b )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64x2`.

**Форма вызова [`XXH_vec_mule`](../hash.lm2#L2929):**

```lm2
hash\xxhash_modern\XXH_vec_mule(input_a input_b)
```

**Реализация в заголовке:** [xxhash.h:4355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355) · [Адаптер LMX: hash.lm2:2922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

Источник: [xxhash.h:4355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355) · [Адаптер LMX: hash.lm2:2922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4355 (xxhash_modern: XXH_vec_mule)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4355) · [Адаптер LMX: hash.lm2:2922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)


<a id="method-capi_dd9e7909556c6d06"></a>
## `XXH_vec_mulo`

Адаптировано из https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `a` | `xxh_u32x4` | Входной вектор с чётными либо нечётными 32-битными элементами, выбранными этим умножением. † |
| `b` | `xxh_u32x4` | Входной вектор с чётными либо нечётными 32-битными элементами, выбранными этим умножением. † |

**Тип результата LMX:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mulo ( xxh_u32x4 a , xxh_u32x4 b )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64x2`.

**Форма вызова [`XXH_vec_mulo`](../hash.lm2#L2936):**

```lm2
hash\xxhash_modern\XXH_vec_mulo(input_a input_b)
```

**Реализация в заголовке:** [xxhash.h:4349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349) · [Адаптер LMX: hash.lm2:2922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

Источник: [xxhash.h:4348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4348) · [Адаптер LMX: hash.lm2:2922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922) · [xxhash.h:4349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349) · [Адаптер LMX: hash.lm2:2922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4349 (xxhash_modern: XXH_vec_mulo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4349) · [Адаптер LMX: hash.lm2:2922](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2922)


<a id="method-capi_707a0b2461c70f17"></a>
## `XXH_vec_revb`

Полифилл для POWER9() из vec_revb().

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `val` | `xxh_u64x2` | Вектор, порядок байтов элементов которого обращается. † |

**Тип результата LMX:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_revb ( xxh_u64x2 val )
```

**Нативный результат:** `XXH_FORCE_INLINE xxh_u64x2`.

**Форма вызова [`XXH_vec_revb`](../hash.lm2#L3006):**

```lm2
hash\xxhash_modern\XXH_vec_revb(input_val)
```

**Реализация в заголовке:** [xxhash.h:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309) · [Адаптер LMX: hash.lm2:3000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-3000)

Источник: [xxhash.h:4306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4306) · [Адаптер LMX: hash.lm2:3000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-3000) · [xxhash.h:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309) · [Адаптер LMX: hash.lm2:3000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-3000)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4309 (xxhash_modern: XXH_vec_revb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4309) · [Адаптер LMX: hash.lm2:3000](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-3000)


<a id="method-capi_040781edb2982009"></a>
## `XXH_versionNumber`

Получает версию xxHash.

### Аргументы

Без аргументов.

**Тип результата LMX:** `XXH_CONSTF_unsigned`.

```c
XXH_PUBLIC_API XXH_CONSTF unsigned XXH_versionNumber ( void )
```

**Результат:** `XXH_VERSION_NUMBER` вызываемой библиотеки.

**Форма вызова [`XXH_versionNumber`](../hash.lm2#L2637):**

```lm2
hash\xxhash_modern\XXH_versionNumber()
```

<a id="worked-capi_040781edb2982009"></a>
**Пример на LMX · `XXH_versionNumber`**

Соберём входные данные для `XXH_versionNumber` в одном описании метода.

```lm2
ReadXXHVersionNumber:
    return: hash\xxhash_modern\XXH_CONSTF_unsigned
    run:
        return: hash\xxhash_modern\XXH_versionNumber()
```

При вызове `run` получим значение типа `XXH_CONSTF_unsigned`. Его можно передать следующему методу с таким же типом входа.

<details>
<summary>Подробности из документации библиотеки</summary>

Это особенно полезно, когда xxHash компилируется как общая библиотека, поскольку возвращаемое значение поступает из библиотеки, а не из файла заголовка.

</details>

**Реализация в заголовке:** [xxhash.h:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-2907) · [Адаптер LMX: hash.lm2:2630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2630)

Источник: [xxhash.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-555) · [Адаптер LMX: hash.lm2:2630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2630) · [xxhash.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-563) · [Адаптер LMX: hash.lm2:2630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2630)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:563 (xxhash_modern: XXH_versionNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-563) · [Адаптер LMX: hash.lm2:2630](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2630)


<a id="method-capi_6dd2b3652beba0d0"></a>
## `XXH_vld1q_u64`

`vld1q_u64`, но быстрее и безопаснее для alignment.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `ptr` | `const: @` | Адрес входной памяти, из которой загружаются элементы вектора. † |

**Тип результата LMX:** `uint64x2_t`.

```c
XXH_FORCE_INLINE uint64x2_t XXH_vld1q_u64 ( void const * ptr )
```

**Нативный результат:** `XXH_FORCE_INLINE uint64x2_t`.

**Форма вызова [`XXH_vld1q_u64`](../hash.lm2#L1152):**

```lm2
hash\xxhash_modern\XXH_vld1q_u64(input_ptr)
```

<details>
<summary>Подробности из документации библиотеки</summary>

В AArch64 невыровненный доступ всегда безопасен, но в ARMv7-a это только
*условно* безопасно (`vld1` имеет bit alignment, такой как `movdq[ua]` в x86).

GCC для AArch64 рассматривает `vld1q_u8` как встроенную функцию, а не как загрузку, поэтому запрещает оптимизацию загрузки и хранения. Поэтому используется прямое разыменование.

В противном случае `vld1q_u8` используется с `vreinterpretq_u8_u64` для безопасной невыровненной нагрузки.

</details>

**Реализация в заголовке — варианты исходников:** [xxhash.h:4148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [Адаптер LMX: hash.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146) · [xxhash.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4153) · [Адаптер LMX: hash.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146)

Источник: [xxhash.h:4134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4134) · [Адаптер LMX: hash.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146) · [xxhash.h:4148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [Адаптер LMX: hash.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4148 (xxhash_modern: XXH_vld1q_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4148) · [Адаптер LMX: hash.lm2:1146](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-1146)


<a id="method-capi_0c78c5dff01fe1c6"></a>
## `XXH_vmlal_high_u32`

XXH_vmlal_low_u32 Предположим, что compiler преобразует это в vmlal_high_u32 на aarch64.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `uint64x2_t` | 64-битный векторный накопитель для добавления произведений выбранных 32-битных элементов. † |
| `lhs` | `uint32x4_t` | Входной вектор с верхними либо нижними элементами, используемыми как множители. † |
| `rhs` | `uint32x4_t` | Входной вектор с верхними либо нижними элементами, используемыми как множители. † |

**Тип результата LMX:** `uint64x2_t`.

```c
XXH_FORCE_INLINE uint64x2_t XXH_vmlal_high_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )
```

**Нативный результат:** `XXH_FORCE_INLINE uint64x2_t`.

**Форма вызова [`XXH_vmlal_high_u32`](../hash.lm2#L2268):**

```lm2
hash\xxhash_modern\XXH_vmlal_high_u32(input_acc input_lhs input_rhs)
```

**Реализация в заголовке — варианты исходников:** [xxhash.h:4176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258) · [xxhash.h:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4191) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

Источник: [xxhash.h:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4188) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258) · [xxhash.h:4176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4176 (xxhash_modern: XXH_vmlal_high_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4176) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)


<a id="method-capi_d326d9fed76989a1"></a>
## `XXH_vmlal_low_u32`

`vmlal_u32` на нижней и старшей половинах вектора.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `acc` | `uint64x2_t` | 64-битный векторный накопитель для добавления произведений выбранных 32-битных элементов. † |
| `lhs` | `uint32x4_t` | Входной вектор с верхними либо нижними элементами, используемыми как множители. † |
| `rhs` | `uint32x4_t` | Входной вектор с верхними либо нижними элементами, используемыми как множители. † |

**Тип результата LMX:** `uint64x2_t`.

```c
XXH_FORCE_INLINE uint64x2_t XXH_vmlal_low_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )
```

**Нативный результат:** `XXH_FORCE_INLINE uint64x2_t`.

**Форма вызова [`XXH_vmlal_low_u32`](../hash.lm2#L2276):**

```lm2
hash\xxhash_modern\XXH_vmlal_low_u32(input_acc input_lhs input_rhs)
```

<details>
<summary>Подробности из документации библиотеки</summary>

Это обходной путь для AArch64 GCC < 11 , который реализовал arm_neon.h с помощью встроенной сборки и поэтому не мог объединить `vget_{low, high}_u32` с `vmlal_u32`.

</details>

**Реализация в заголовке — варианты исходников:** [xxhash.h:4169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258) · [xxhash.h:4184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4184) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

Источник: [xxhash.h:4159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4159) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258) · [xxhash.h:4169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4169 (xxhash_modern: XXH_vmlal_low_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4169) · [Адаптер LMX: hash.lm2:2258](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2258)


<a id="method-capi_ae623d17919ef79c"></a>
## `XXH_writeLE64`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `dst` | `@` | Целевое хранилище результата операции. † |
| `v64` | `xxh_u64` | 64-битное значение для записи в память младшими байтами вперёд. † |

```c
XXH_FORCE_INLINE void XXH_writeLE64 ( void * dst , xxh_u64 v64 )
```

**Нативный результат:** `XXH_FORCE_INLINE void`.

**Форма вызова [`XXH_writeLE64`](../hash.lm2#L2110):**

```lm2
hash\xxhash_modern\XXH_writeLE64(input_dst input_v64)
```

**Реализация в заголовке:** [xxhash.h:4987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987) · [Адаптер LMX: hash.lm2:2104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2104)

Источник: [xxhash.h:4987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987) · [Адаптер LMX: hash.lm2:2104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2104)

**По теме:** [DevDocs: Массивы: представление данных в C](https://devdocs.io/c/language/array) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4987 (xxhash_modern: XXH_writeLE64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4987) · [Адаптер LMX: hash.lm2:2104](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2104)


<a id="method-capi_158afc6641faedb2"></a>
## `XXH_xorshift64`

Кажется, по какой-то причине код на GCC получается немного лучше.

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `v64` | `xxh_u64` | Входное слово для объединения исключающим ИЛИ со своей сдвинутой копией. † |
| `shift` | `int` | Число битов сдвига входного слова перед исключающим ИЛИ. † |

**Тип результата LMX:** `XXH_CONSTF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_CONSTF xxh_u64 XXH_xorshift64 ( xxh_u64 v64 , int shift )
```

**Нативный результат:** `XXH_FORCE_INLINE XXH_CONSTF xxh_u64`.

**Форма вызова [`XXH_xorshift64`](../hash.lm2#L2521):**

```lm2
hash\xxhash_modern\XXH_xorshift64(input_v64 input_shift)
```

**Реализация в заголовке:** [xxhash.h:4618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618) · [Адаптер LMX: hash.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2513)

Источник: [xxhash.h:4617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4617) · [Адаптер LMX: hash.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2513) · [xxhash.h:4618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618) · [Адаптер LMX: hash.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2513)

**По теме:** [DevDocs: Арифметические и битовые операции C: по теме](https://devdocs.io/c/language/operator_arithmetic) · [Википедия: Хеш-функция](https://ru.wikipedia.org/wiki/%D0%A5%D0%B5%D1%88-%D1%84%D1%83%D0%BD%D0%BA%D1%86%D0%B8%D1%8F) · [Исходник C: xxhash.h:4618 (xxhash_modern: XXH_xorshift64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=ru#line-4618) · [Адаптер LMX: hash.lm2:2513](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=ru#line-2513)
