# text_hash_extra:xxhash_modern — method reference

Pinned source version: `0.8.4`. License: BSD-2-Clause.

<a id="example"></a>
## LMX example · `XXH32`

Compute a 32-bit hash of the three ASCII bytes `abc` with seed 0.

```lm2
TextHash:
    const: bytes :@
    return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        length :size_t 3
        seed :hash\xxhash_modern\XXH32_hash_t 0
        return: hash\xxhash_modern\XXH32(bytes length seed)
```

The result is 852579327. Reproducing the value requires the same bytes, length and seed.

[`XXH32`](#method-capi_327485432ae5d732)

## Practical examples

- [Hash bytes beyond an embedded zero](#scenario-xxhash-binary-length)
- [Serialize a 128-bit hash portably](#scenario-xxhash-canonical-128)
- [Read an intermediate hash and continue the stream](#scenario-xxhash-stream-snapshot)

## Function examples

[`XXH32_createState`](#worked-capi_5f5baa759e6ce78c) · [`XXH32_digest`](#worked-capi_b75898e006e14d91) · [`XXH32_hashFromCanonical`](#worked-capi_1a816a8a97e669ae) · [`XXH3_64bits_reset`](#worked-capi_e1a146a1d437ea73)

[`XXH3_generateSecret`](#worked-capi_8cc758caf46133f6) · [`XXH64_createState`](#worked-capi_ad37dd8a3a733aff) · [`XXH64_digest`](#worked-capi_0dc543cb77af2d6b) · [`XXH_mult32to64`](#worked-capi_fc3a42549028395c)

[`XXH_versionNumber`](#worked-capi_040781edb2982009)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_7da40c924800d3bd"></a>
## `XXH128`

Calculates the 128-bit hash of `data` using XXH3.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `len` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash's output predictably. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128 ( XXH_NOESCAPE const void * data , size_t len , XXH64_hash_t seed )
```

**Result:** The calculated 128-bit XXH3 value.

**Call shape [`XXH128`](../hash.lm2#L1889):**

```lm2
hash\xxhash_modern\XXH128(input_data input_len input_seed)
```

<details>
<summary>Details from the library documentation</summary>

pre:
The memory between `data` and `data` + `len` must be valid,
readable, contiguous memory. However, if `len` is `0`, `data` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:7328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7328) · [LMX adapter: hash.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1878)

Source: [xxhash.h:1815](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1815) · [LMX adapter: hash.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1878) · [xxhash.h:1831](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1831) · [LMX adapter: hash.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1831 (xxhash_modern: XXH128)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1831) · [LMX adapter: hash.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1878)


<a id="method-capi_a977de4c77947022"></a>
## `XXH128_canonicalFromHash`

Converts an `XXH128_hash_t` to a big endian `XXH128_canonical_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@XXH_NOESCAPE_XXH128_canonical_t` | The `XXH128_canonical_t` pointer to be stored to. |
| `hash` | `XXH128_hash_t` | The `XXH128_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH128_canonicalFromHash ( XXH_NOESCAPE XXH128_canonical_t * dst , XXH128_hash_t hash )
```

**Native result:** `void`.

**Call shape [`XXH128_canonicalFromHash`](../hash.lm2#L1660):**

```lm2
hash\xxhash_modern\XXH128_canonicalFromHash(input_dst input_hash)
```

<details>
<summary>Details from the library documentation</summary>

dst must not be `NULL`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

</details>

**Implementation in header:** [xxhash.h:7422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7422) · [LMX adapter: hash.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1653)

Source: [xxhash.h:1601](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1601) · [LMX adapter: hash.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1653) · [xxhash.h:1611](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1611) · [LMX adapter: hash.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1653)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1611 (xxhash_modern: XXH128_canonicalFromHash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1611) · [LMX adapter: hash.lm2:1653](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1653)

<a id="scenario-xxhash-canonical-128"></a>
**Serialize a 128-bit hash portably**

Hash asset/texture.png with XXH3 and convert the 128-bit result into 16 canonical bytes.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/hash.lm2"
include: "../bindings/extensions/xxhash_modern.lm2"

XxhashCanonical128:
    return: int
    run:
        name :[]char "asset/texture.png"
        value :hash\xxhash_modern\XXH128_hash_t hash\XXH3_128bits(@name[0] 17)
        XxhashNative\Canonical128: bytes
        hash\XXH128_canonicalFromHash(@bytes value)
        restored :hash\xxhash_modern\XXH128_hash_t hash\XXH128_hashFromCanonical(@bytes)
        if: restored\low64 != value\low64 || restored\high64 != value\high64
            return: 1
        if: bytes\digest[0] != ((value\high64 >> 56) & 255)
            return: 1
        if: bytes\digest[15] != (value\low64 & 255)
            return: 1
        Standard\puts("xxhash-canonical-128: ok")
        return: 0
```

Decoding restores both 64-bit halves. The first byte is the most significant byte of the high half, making the saved representation independent of CPU byte order.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-canonical-128.lm3&lang=en&ref=main#line-1)


<a id="method-capi_82050e4386a73973"></a>
## `XXH128_cmp`

Compares two `XXH128_hash_t`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h128_1` | `@XXH_NOESCAPE_const_void` | Left-hand side value |
| `h128_2` | `@XXH_NOESCAPE_const_void` | Right-hand side value |

**LMX result type:** `XXH_PUREF_int`.

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_cmp ( XXH_NOESCAPE const void * h128_1 , XXH_NOESCAPE const void * h128_2 )
```

**Result:** >0 if `h128_1`  > `h128_2`
=0 if `h128_1` == `h128_2`
<0 if `h128_1`  < `h128_2`

**Call shape [`XXH128_cmp`](../hash.lm2#L2749):**

```lm2
hash\xxhash_modern\XXH128_cmp(input_h128_1 input_h128_2)
```

<details>
<summary>Details from the library documentation</summary>

This comparator is compatible with stdlib's `qsort()`/`bsearch()`.

</details>

**Implementation in header:** [xxhash.h:7408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7408) · [LMX adapter: hash.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2741)

Source: [xxhash.h:1582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1582) · [LMX adapter: hash.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2741) · [xxhash.h:1594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1594) · [LMX adapter: hash.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2741)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1594 (xxhash_modern: XXH128_cmp)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1594) · [LMX adapter: hash.lm2:2741](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2741)


<a id="method-capi_f83924b708b24616"></a>
## `XXH128_hashFromCanonical`

Converts an `XXH128_canonical_t` to a native `XXH128_hash_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@XXH_NOESCAPE_const_XXH128_canonical_t` | The `XXH128_canonical_t` to convert. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128_hashFromCanonical ( XXH_NOESCAPE const XXH128_canonical_t * src )
```

**Result:** The converted hash.

**Call shape [`XXH128_hashFromCanonical`](../hash.lm2#L2689):**

```lm2
hash\xxhash_modern\XXH128_hashFromCanonical(input_src)
```

<details>
<summary>Details from the library documentation</summary>

src must not be `NULL`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

</details>

**Implementation in header:** [xxhash.h:7435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7435) · [LMX adapter: hash.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2682)

Source: [xxhash.h:1613](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1613) · [LMX adapter: hash.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2682) · [xxhash.h:1624](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1624) · [LMX adapter: hash.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2682)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1624 (xxhash_modern: XXH128_hashFromCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1624) · [LMX adapter: hash.lm2:2682](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2682)


<a id="method-capi_b00a50d9054b3b6e"></a>
## `XXH128_isEqual`

Check equality of two XXH128_hash_t values

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h1` | `XXH128_hash_t` | The 128-bit hash value. |
| `h2` | `XXH128_hash_t` | Another 128-bit hash value. |

**LMX result type:** `XXH_PUREF_int`.

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_isEqual ( XXH128_hash_t h1 , XXH128_hash_t h2 )
```

**Result:** `1` if `h1` and `h2` are equal.
`0` if they are not.

**Call shape [`XXH128_isEqual`](../hash.lm2#L1110):**

```lm2
hash\xxhash_modern\XXH128_isEqual(input_h1 input_h2)
```

**Implementation in header:** [xxhash.h:7397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7397) · [LMX adapter: hash.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1102)

Source: [xxhash.h:1571](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1571) · [LMX adapter: hash.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1102) · [xxhash.h:1580](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1580) · [LMX adapter: hash.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1102)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1580 (xxhash_modern: XXH128_isEqual)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1580) · [LMX adapter: hash.lm2:1102](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1102)


<a id="method-capi_53d980204113a47b"></a>
## `XXH128_mix32B`

A bit slower than XXH3_mix16B, but handles multiply by zero better.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `XXH128_hash_t` | Current two-word 128-bit accumulator combined with the next 32 input bytes. † |
| `input_1` | `const: @xxh_u8` | One of the two 16-byte input regions combined into the accumulator. † |
| `input_2` | `const: @xxh_u8` | One of the two 16-byte input regions combined into the accumulator. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH128_mix32B ( XXH128_hash_t acc , const xxh_u8 * input_1 , const xxh_u8 * input_2 , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape [`XXH128_mix32B`](../hash.lm2#L1178):**

```lm2
hash\xxhash_modern\XXH128_mix32B(input_acc input_input_1 input_input_2 input_secret input_seed)
```

**Implementation in header:** [xxhash.h:7064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7064) · [LMX adapter: hash.lm2:1166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1166)

Source: [xxhash.h:7060](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7060) · [LMX adapter: hash.lm2:1166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1166) · [xxhash.h:7064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7064) · [LMX adapter: hash.lm2:1166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1166)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7064 (xxhash_modern: XXH128_mix32B)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7064) · [LMX adapter: hash.lm2:1166](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1166)


<a id="method-capi_327485432ae5d732"></a>
## `XXH32`

Calculates the 32-bit hash of `input` using xxHash32.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |
| `seed` | `XXH32_hash_t` | The 32-bit seed to alter the hash's output predictably. |

**LMX result type:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32 ( const void * input , size_t length , XXH32_hash_t seed )
```

**Result:** The calculated 32-bit xxHash32 value.

**Call shape [`XXH32`](../hash.lm2#L1427):**

```lm2
hash\xxhash_modern\XXH32(input_input input_length input_seed)
```

<details>
<summary>Details from the library documentation</summary>

pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3207) · [LMX adapter: hash.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1416)

Source: [xxhash.h:628](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-628) · [LMX adapter: hash.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1416) · [xxhash.h:644](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-644) · [LMX adapter: hash.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1416)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:644 (xxhash_modern: XXH32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-644) · [LMX adapter: hash.lm2:1416](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1416)

<a id="scenario-xxhash-binary-length"></a>
**Hash bytes beyond an embedded zero**

Use the four bytes a, b, zero and c. Pass an explicit length to XXH32 so the zero does not truncate the message as a string terminator.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/hash.lm2"

XxhashBinaryLength:
    return: int
    run:
        known :[]char "abc"
        bytes :[]uchar [97 98 0 99]
        hash\xxhash_modern\XXH32_hash_t:
            whole := hash\XXH32(@bytes[0] 4 0)
            prefix := hash\XXH32(@bytes[0] 2 0)
        if: whole = prefix || hash\XXH32(@known[0] 3 0) != 0x32d153ff
            return: 1
        if: hash\XXH32(@bytes[0] 4 42) = whole
            return: 1
        Standard\puts("xxhash-binary-length: ok")
        return: 0
```

The four-byte hash differs from the two-byte prefix hash. The known “abc” vector also gives 0x32D153FF with seed zero.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-binary-length.lm3&lang=en&ref=main#line-1)


<a id="method-capi_f930caf481ee0e13"></a>
## `XXH32_canonicalFromHash`

Converts an `XXH32_hash_t` to a big endian `XXH32_canonical_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@XXH32_canonical_t` | The `XXH32_canonical_t` pointer to be stored to. |
| `hash` | `XXH32_hash_t` | The `XXH32_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )
```

**Native result:** `void`.

**Call shape [`XXH32_canonicalFromHash`](../hash.lm2#L1591):**

```lm2
hash\xxhash_modern\XXH32_canonicalFromHash(input_dst input_hash)
```

<details>
<summary>Details from the library documentation</summary>

dst must not be `NULL`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

</details>

**Implementation in header:** [xxhash.h:3324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3324) · [LMX adapter: hash.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1584)

Source: [xxhash.h:759](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-759) · [LMX adapter: hash.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1584) · [xxhash.h:770](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-770) · [LMX adapter: hash.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1584)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:770 (xxhash_modern: XXH32_canonicalFromHash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-770) · [LMX adapter: hash.lm2:1584](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1584)


<a id="method-capi_5218d1d4ff9231ce"></a>
## `XXH32_consumeLong`

Consumes a block of data for XXH32().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `xxh_u32_ptr_XXH_RESTRICT` | In/out accumulator lanes updated while consuming long input blocks. † |
| `input` | `xxh_u8_const_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `const: @xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH32_consumeLong ( xxh_u32 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

**Result:** the end input pointer.

**Call shape [`XXH32_consumeLong`](../hash.lm2#L2468):**

```lm2
hash\xxhash_modern\XXH32_consumeLong(input_acc input_input input_len input_align)
```

**Implementation in header:** [xxhash.h:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3037) · [LMX adapter: hash.lm2:2454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2454)

Source: [xxhash.h:3030](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3030) · [LMX adapter: hash.lm2:2454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2454) · [xxhash.h:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3037) · [LMX adapter: hash.lm2:2454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2454)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3037 (xxhash_modern: XXH32_consumeLong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3037) · [LMX adapter: hash.lm2:2454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2454)


<a id="method-capi_f0ff099a1bef78b9"></a>
## `XXH32_copyState`

Copies one `XXH32_state_t` to another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst_state` | `@XXH32_state_t` | The state to copy to. |
| `src_state` | `const: @XXH32_state_t` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )
```

**Native result:** `void`.

**Call shape [`XXH32_copyState`](../hash.lm2#L1633):**

```lm2
hash\xxhash_modern\XXH32_copyState(input_dst_state input_src_state)
```

<details>
<summary>Details from the library documentation</summary>

dst_state and `src_state` must not be `NULL` and must not overlap.

pre:

</details>

**Implementation in header:** [xxhash.h:3242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3242) · [LMX adapter: hash.lm2:1626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1626)

Source: [xxhash.h:680](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-680) · [LMX adapter: hash.lm2:1626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1626) · [xxhash.h:688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-688) · [LMX adapter: hash.lm2:1626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1626)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:688 (xxhash_modern: XXH32_copyState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-688) · [LMX adapter: hash.lm2:1626](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1626)


<a id="method-capi_5f5baa759e6ce78c"></a>
## `XXH32_createState`

Allocates an `XXH32_state_t`.

### Arguments

No arguments.

**LMX result type:** `@XXH_MALLOCF_XXH32_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH32_state_t * XXH32_createState ( void )
```

**Result:** An allocated pointer of `XXH32_state_t` on success.
`NULL` on failure.

**Call shape [`XXH32_createState`](../hash.lm2#L2606):**

```lm2
hash\xxhash_modern\XXH32_createState()
```

<a id="worked-capi_5f5baa759e6ce78c"></a>
**LMX example · `XXH32_createState`**

Save the address returned by `XXH32_createState` and check it before accessing the data.

```lm2
address :@hash\xxhash_modern\XXH_MALLOCF_XXH32_state_t hash\xxhash_modern\XXH32_createState()
hasAddress :int (address != 0)
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

note: Must be freed with XXH32_freeState().

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3230) · [LMX adapter: hash.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2599)

Source: [xxhash.h:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-656) · [LMX adapter: hash.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2599) · [xxhash.h:666](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-666) · [LMX adapter: hash.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2599)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:666 (xxhash_modern: XXH32_createState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-666) · [LMX adapter: hash.lm2:2599](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2599)


<a id="method-capi_b75898e006e14d91"></a>
## `XXH32_digest`

Returns the calculated hash value from an `XXH32_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `const: @XXH32_state_t` | The state struct to calculate the hash from. |

**LMX result type:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_digest ( const XXH32_state_t * statePtr )
```

**Result:** The calculated 32-bit xxHash32 value from that state.

**Call shape [`XXH32_digest`](../hash.lm2#L2773):**

```lm2
hash\xxhash_modern\XXH32_digest(input_statePtr)
```

<a id="worked-capi_b75898e006e14d91"></a>
**LMX example · `XXH32_digest`**

Collect the inputs of `XXH32_digest` in one method description.

```lm2
ReadXXH32Digest:
    const: statePtr :@hash\xxhash_modern\XXH32_state_t
    return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        return: hash\xxhash_modern\XXH32_digest(statePtr)
```

Calling `run` yields a `XXH_PUREF_XXH32_hash_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
Calling XXH32_digest() will not affect `statePtr`, so you can update,
digest, and update again.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3305) · [LMX adapter: hash.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2766)

Source: [xxhash.h:731](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-731) · [LMX adapter: hash.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2766) · [xxhash.h:747](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-747) · [LMX adapter: hash.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2766)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:747 (xxhash_modern: XXH32_digest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-747) · [LMX adapter: hash.lm2:2766](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2766)


<a id="method-capi_4857118e968f6b43"></a>
## `XXH32_endian_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed` | `xxh_u32` | Seed mixed into the hash calculation. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `XXH_PUREF_xxh_u32`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_endian_align ( const xxh_u8 * input , size_t len , xxh_u32 seed , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Call shape [`XXH32_endian_align`](../hash.lm2#L2177):**

```lm2
hash\xxhash_modern\XXH32_endian_align(input_input input_len input_seed input_align)
```

**Implementation in header:** [xxhash.h:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3181) · [LMX adapter: hash.lm2:2165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2165)

Source: [xxhash.h:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3181) · [LMX adapter: hash.lm2:2165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2165)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3181 (xxhash_modern: XXH32_endian_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3181) · [LMX adapter: hash.lm2:2165](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2165)


<a id="method-capi_07a17da11114e842"></a>
## `XXH32_freeState`

Frees an `XXH32_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | A pointer to an `XXH32_state_t` allocated with `XXH32_createState`(). |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )
```

**Result:** `XXH_OK`.

**Call shape [`XXH32_freeState`](../hash.lm2#L2636):**

```lm2
hash\xxhash_modern\XXH32_freeState(input_statePtr)
```

<details>
<summary>Details from the library documentation</summary>

note: `statePtr` must be allocated with XXH32_createState().

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3235) · [LMX adapter: hash.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2629)

Source: [xxhash.h:667](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-667) · [LMX adapter: hash.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2629) · [xxhash.h:679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-679) · [LMX adapter: hash.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2629)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:679 (xxhash_modern: XXH32_freeState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-679) · [LMX adapter: hash.lm2:2629](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2629)


<a id="method-capi_1a816a8a97e669ae"></a>
## `XXH32_hashFromCanonical`

Converts an `XXH32_canonical_t` to a native `XXH32_hash_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `const: @XXH32_canonical_t` | The `XXH32_canonical_t` to convert. |

**LMX result type:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )
```

**Result:** The converted hash.

**Call shape [`XXH32_hashFromCanonical`](../hash.lm2#L2761):**

```lm2
hash\xxhash_modern\XXH32_hashFromCanonical(input_src)
```

<a id="worked-capi_1a816a8a97e669ae"></a>
**LMX example · `XXH32_hashFromCanonical`**

Collect the inputs of `XXH32_hashFromCanonical` in one method description.

```lm2
ReadXXH32HashFromCanonical:
    const: src :@hash\xxhash_modern\XXH32_canonical_t
    return: hash\xxhash_modern\XXH_PUREF_XXH32_hash_t
    run:
        return: hash\xxhash_modern\XXH32_hashFromCanonical(src)
```

Calling `run` yields a `XXH_PUREF_XXH32_hash_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

src must not be `NULL`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

</details>

**Implementation in header:** [xxhash.h:3331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3331) · [LMX adapter: hash.lm2:2754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2754)

Source: [xxhash.h:772](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-772) · [LMX adapter: hash.lm2:2754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2754) · [xxhash.h:784](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-784) · [LMX adapter: hash.lm2:2754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2754)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:784 (xxhash_modern: XXH32_hashFromCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-784) · [LMX adapter: hash.lm2:2754](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2754)


<a id="method-capi_2ee85297ab4566e6"></a>
## `XXH32_initAccs`

Sets up the initial accumulator state for XXH32().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `@xxh_u32` | Destination array for the initialized hash-accumulator lanes. † |
| `seed` | `xxh_u32` | Seed mixed into the hash calculation. † |

```c
XXH_FORCE_INLINE void XXH32_initAccs ( xxh_u32 * acc , xxh_u32 seed )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH32_initAccs`](../hash.lm2#L2207):**

```lm2
hash\xxhash_modern\XXH32_initAccs(input_acc input_seed)
```

**Implementation in header:** [xxhash.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3021) · [LMX adapter: hash.lm2:2200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2200)

Source: [xxhash.h:3016](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3016) · [LMX adapter: hash.lm2:2200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2200) · [xxhash.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3021) · [LMX adapter: hash.lm2:2200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2200)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3021 (xxhash_modern: XXH32_initAccs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3021) · [LMX adapter: hash.lm2:2200](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2200)


<a id="method-capi_e6443bdf92ae6edc"></a>
## `XXH32_mergeAccs`

Merges the accumulator lanes together for XXH32()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `const: @xxh_u32` | Input accumulator lanes folded into the final combined hash state. † |

**LMX result type:** `XXH_PUREF_xxh_u32`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_mergeAccs ( const xxh_u32 * acc )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Call shape [`XXH32_mergeAccs`](../hash.lm2#L2784):**

```lm2
hash\xxhash_modern\XXH32_mergeAccs(input_acc)
```

**Implementation in header:** [xxhash.h:3064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3064) · [LMX adapter: hash.lm2:2778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2778)

Source: [xxhash.h:3059](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3059) · [LMX adapter: hash.lm2:2778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2778) · [xxhash.h:3064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3064) · [LMX adapter: hash.lm2:2778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2778)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3064 (xxhash_modern: XXH32_mergeAccs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3064) · [LMX adapter: hash.lm2:2778](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2778)


<a id="method-capi_7ed9c99e4054dc25"></a>
## `XXH32_reset`

Resets an `XXH32_state_t` to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | The state struct to reset. |
| `seed` | `XXH32_hash_t` | The 32-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_reset ( XXH32_state_t * statePtr , XXH32_hash_t seed )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH32_reset`](../hash.lm2#L1605):**

```lm2
hash\xxhash_modern\XXH32_reset(input_statePtr input_seed)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note: This function resets and seeds a state. Call it before `XXH32_update`().

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3248) · [LMX adapter: hash.lm2:1596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1596)

Source: [xxhash.h:690](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-690) · [LMX adapter: hash.lm2:1596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1596) · [xxhash.h:706](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-706) · [LMX adapter: hash.lm2:1596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1596)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:706 (xxhash_modern: XXH32_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-706) · [LMX adapter: hash.lm2:1596](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1596)


<a id="method-capi_afd807ac54ad629a"></a>
## `XXH32_update`

Consumes a block of `input` to an `XXH32_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | The state struct to update. |
| `input` | `const: @` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_update ( XXH32_state_t * statePtr , const void * input , size_t length )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH32_update`](../hash.lm2#L1621):**

```lm2
hash\xxhash_modern\XXH32_update(input_statePtr input_input input_length)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

note: Call this to incrementally consume blocks of data.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3259) · [LMX adapter: hash.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1610)

Source: [xxhash.h:708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-708) · [LMX adapter: hash.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1610) · [xxhash.h:729](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-729) · [LMX adapter: hash.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1610)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:729 (xxhash_modern: XXH32_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-729) · [LMX adapter: hash.lm2:1610](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1610)


<a id="method-capi_43c05cb1f434a727"></a>
## `XXH3_128bits`

Calculates 128-bit unseeded variant of XXH3 of `data.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits ( XXH_NOESCAPE const void * data , size_t len )
```

**Result:** The calculated 128-bit variant of XXH3 value.

The 128-bit variant of XXH3 has more strength, but it has a bit of overhead
for shorter inputs.

This is equivalent to `XXH3_128bits_withSeed`() with a seed of `0`, however
it may have slightly better performance due to constant propagation of the
defaults.

**Call shape [`XXH3_128bits`](../hash.lm2#L1860):**

```lm2
hash\xxhash_modern\XXH3_128bits(input_data input_len)
```

<details>
<summary>Details from the library documentation</summary>

see: XXH3_128bits_withSeed(), XXH3_128bits_withSecret(): other seeding variants
see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:7292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7292) · [LMX adapter: hash.lm2:1849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1849)

Source: [xxhash.h:1380](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1380) · [LMX adapter: hash.lm2:1849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1849) · [xxhash.h:1398](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1398) · [LMX adapter: hash.lm2:1849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1849)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1398 (xxhash_modern: XXH3_128bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1398) · [LMX adapter: hash.lm2:1849](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1849)


<a id="method-capi_9cd0c73b7a01d08f"></a>
## `XXH3_128bits_digest`

Returns the calculated XXH3 128-bit hash value from an `XXH3_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH3_state_t` | The state struct to calculate the hash from. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )
```

**Result:** The calculated XXH3 128-bit hash value from that state.

**Call shape [`XXH3_128bits_digest`](../hash.lm2#L2701):**

```lm2
hash\xxhash_modern\XXH3_128bits_digest(input_statePtr)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
Calling XXH3_128bits_digest() will not affect `statePtr`, so you can update,
digest, and update again.

</details>

**Implementation in header:** [xxhash.h:7377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7377) · [LMX adapter: hash.lm2:2694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2694)

Source: [xxhash.h:1549](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1549) · [LMX adapter: hash.lm2:2694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2694) · [xxhash.h:1564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1564) · [LMX adapter: hash.lm2:2694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2694)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1564 (xxhash_modern: XXH3_128bits_digest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1564) · [LMX adapter: hash.lm2:2694](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2694)


<a id="method-capi_20769341237e24ab"></a>
## `XXH3_128bits_internal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | 64-bit seed selecting this hash's initial mixing values. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `f_hl128` | `XXH3_hashLong128_f` | Implementation callback used to hash long inputs into a 128-bit result. † |

**LMX result type:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_128bits_internal ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong128_f f_hl128 )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape [`XXH3_128bits_internal`](../hash.lm2#L1470):**

```lm2
hash\xxhash_modern\XXH3_128bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hl128)
```

**Implementation in header:** [xxhash.h:7268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7268) · [LMX adapter: hash.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1454)

Source: [xxhash.h:7268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7268) · [LMX adapter: hash.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1454)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7268 (xxhash_modern: XXH3_128bits_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7268) · [LMX adapter: hash.lm2:1454](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1454)


<a id="method-capi_c295a4eb7bfa9f71"></a>
## `XXH3_128bits_reset`

Resets an `XXH3_state_t` to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_128bits_reset`](../hash.lm2#L2670):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset(input_statePtr)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
- This function resets `statePtr` and generate a secret with default parameters.
- Call it before `XXH3_128bits_update`().
- Digest will be equivalent to `XXH3_128bits()`.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:7343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7343) · [LMX adapter: hash.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2663)

Source: [xxhash.h:1462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1462) · [LMX adapter: hash.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2663) · [xxhash.h:1480](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1480) · [LMX adapter: hash.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2663)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1480 (xxhash_modern: XXH3_128bits_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1480) · [LMX adapter: hash.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2663)


<a id="method-capi_32669b2540cba4e5"></a>
## `XXH3_128bits_reset_withSecret`

Resets an `XXH3_state_t` with secret data to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |
| `secret` | `@XXH_NOESCAPE_const_void` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSecret ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

`secret` is referenced, it _must outlive_ the hash streaming session.
Similar to one-shot API, `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`,
and the quality of produced hash values depends on secret's entropy
(secret's content should look like a bunch of random bytes).
When in doubt about the randomness of a candidate `secret`,
consider employing `XXH3_generateSecret()` instead (see below).

**Call shape [`XXH3_128bits_reset_withSecret`](../hash.lm2#L1738):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecret(input_statePtr input_secret input_secretSize)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:7350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7350) · [LMX adapter: hash.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)

Source: [xxhash.h:1502](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1502) · [LMX adapter: hash.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723) · [xxhash.h:1524](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1524) · [LMX adapter: hash.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1524 (xxhash_modern: XXH3_128bits_reset_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1524) · [LMX adapter: hash.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)


<a id="method-capi_beda811d0ec6b580"></a>
## `XXH3_128bits_reset_withSecretandSeed`

Resets an `XXH3_state_t` with secret data to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | A pointer to an `XXH3_state_t` allocated with `XXH3_createState`(). |
| `secret` | `@XXH_NOESCAPE_const_void` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |
| `seed64` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_128bits_reset_withSecretandSeed`](../hash.lm2#L1780):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
```

<details>
<summary>Details from the library documentation</summary>

see: XXH3_64bits_withSecretandSeed(). Contract is identical.

Note: there was a bug in an earlier version of this function (<= v0.8.2)
that would make it generate an incorrect hash value
when `seed` == 0 and `length` < XXH3_MIDSIZE_MAX
and `secret` is different from XXH3_generateSecret_fromSeed().
As stated in the contract, the correct hash result must be
the same as XXH3_128bits_withSeed() when `length` <= XXH3_MIDSIZE_MAX.
Results generated by this older version are wrong, hence not comparable.

</details>

**Implementation in header:** [xxhash.h:7364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7364) · [LMX adapter: hash.lm2:1767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1767)

Source: [xxhash.h:2019](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2019) · [LMX adapter: hash.lm2:1767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1767) · [xxhash.h:2041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2041) · [LMX adapter: hash.lm2:1767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2041 (xxhash_modern: XXH3_128bits_reset_withSecretandSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2041) · [LMX adapter: hash.lm2:1767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1767)


<a id="method-capi_c950430659a45a49"></a>
## `XXH3_128bits_reset_withSeed`

Resets an `XXH3_state_t` with 64-bit seed to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_128bits_reset_withSeed`](../hash.lm2#L1674):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSeed(input_statePtr input_seed)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
- This function resets `statePtr` and generate a secret from `seed`.
- Call it before `XXH3_128bits_update`().
- Digest will be equivalent to `XXH3_128bits_withSeed()`.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:7357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7357) · [LMX adapter: hash.lm2:1665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

Source: [xxhash.h:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1482) · [LMX adapter: hash.lm2:1665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665) · [xxhash.h:1501](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1501) · [LMX adapter: hash.lm2:1665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1501 (xxhash_modern: XXH3_128bits_reset_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1501) · [LMX adapter: hash.lm2:1665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)


<a id="method-capi_4eda636f720c2859"></a>
## `XXH3_128bits_update`

Consumes a block of `input` to an `XXH3_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to update. |
| `input` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_update ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_128bits_update`](../hash.lm2#L1710):**

```lm2
hash\xxhash_modern\XXH3_128bits_update(input_statePtr input_input input_length)
```

<details>
<summary>Details from the library documentation</summary>

Call this to incrementally consume blocks of data.

statePtr must not be `NULL`.

pre:
note:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

</details>

**Implementation in header:** [xxhash.h:7371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7371) · [LMX adapter: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1699)

Source: [xxhash.h:1526](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1526) · [LMX adapter: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1699) · [xxhash.h:1547](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1547) · [LMX adapter: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1699)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1547 (xxhash_modern: XXH3_128bits_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1547) · [LMX adapter: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1699)


<a id="method-capi_4795460fc2bc5511"></a>
## `XXH3_128bits_withSecret`

Calculates 128-bit variant of XXH3 with a custom "secret".

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `len` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `secret` | `@XXH_NOESCAPE_const_void` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecret ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize )
```

**Result:** The calculated 128-bit variant of XXH3 value.

It's possible to provide any blob of bytes as a "secret" to generate the hash. This makes it more difficult for an external actor to prepare an intentional collision. The main condition is that `secretSize` *must* be large enough (>= `XXH3_SECRET_SIZE_MIN`).

However, the quality of the secret impacts the dispersion of the hash algorithm. Therefore, the secret _must_ look like a bunch of random bytes. Avoid "trivial" or structured data such as repeated sequences or a text document.

Whenever in doubt about the "randomness" of the blob of bytes,
consider employing `XXH3_generateSecret`() instead (see below). It will generate a proper high entropy secret derived from the blob of bytes. Another advantage of using XXH3_generateSecret() is that
it guarantees that all bits within the initial blob of bytes
will impact every bit of the output.

This is not necessarily the case when using the blob of bytes directly
because, when hashing _small_ inputs, only a portion of the secret is employed.

**Call shape [`XXH3_128bits_withSecret`](../hash.lm2#L1949):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecret(input_data input_len input_secret input_secretSize)
```

<details>
<summary>Details from the library documentation</summary>

see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:7301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7301) · [LMX adapter: hash.lm2:1927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1927)

Source: [xxhash.h:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1419) · [LMX adapter: hash.lm2:1927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1927) · [xxhash.h:1446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1446) · [LMX adapter: hash.lm2:1927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1927)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1446 (xxhash_modern: XXH3_128bits_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1446) · [LMX adapter: hash.lm2:1927](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1927)


<a id="method-capi_25f409cf9aed049c"></a>
## `XXH3_128bits_withSecretandSeed`

Calculates 128-bit seeded variant of XXH3 hash of `data.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | The memory segment to be hashed, at least `len` bytes in size. |
| `length` | `size_t` | The length of `data`, in bytes. |
| `secret` | `@XXH_NOESCAPE_const_void` | The secret used to alter hash result predictably. |
| `secretSize` | `size_t` | The length of `secret`, in bytes (must be >= XXH3_SECRET_SIZE_MIN) |
| `seed64` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecretandSeed ( XXH_NOESCAPE const void * input , size_t length , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_128bits_withSecretandSeed`](../hash.lm2#L2017):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input_input input_length input_secret input_secretSize input_seed64)
```

<details>
<summary>Details from the library documentation</summary>

see: XXH3_64bits_withSecretandSeed(): contract is the same.

</details>

**Implementation in header:** [xxhash.h:7319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7319) · [LMX adapter: hash.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2002)

Source: [xxhash.h:1981](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1981) · [LMX adapter: hash.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2002) · [xxhash.h:1996](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1996) · [LMX adapter: hash.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2002)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1996 (xxhash_modern: XXH3_128bits_withSecretandSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1996) · [LMX adapter: hash.lm2:2002](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2002)


<a id="method-capi_c6ef21c21ae38a99"></a>
## `XXH3_128bits_withSeed`

Calculates 128-bit seeded variant of XXH3 hash of `data.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSeed ( XXH_NOESCAPE const void * data , size_t len , XXH64_hash_t seed )
```

**Result:** The calculated 128-bit variant of XXH3 value.

**Call shape [`XXH3_128bits_withSeed`](../hash.lm2#L1898):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSeed(input_data input_len input_seed)
```

<details>
<summary>Details from the library documentation</summary>

note:
seed == 0 produces the same results as `XXH3_64bits`().

This variant generates a custom secret on the fly based on default secret
altered using the `seed` value.

While this operation is decently fast, note that it's not completely free.

see: XXH3_128bits(), XXH3_128bits_withSecret(): other seeding variants
see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:7310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7310) · [LMX adapter: hash.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1878)

Source: [xxhash.h:1399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1399) · [LMX adapter: hash.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1878) · [xxhash.h:1418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1418) · [LMX adapter: hash.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1878)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1418 (xxhash_modern: XXH3_128bits_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1418) · [LMX adapter: hash.lm2:1878](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1878)


<a id="method-capi_ef396c0b182c0973"></a>
## `XXH3_64bits`

Calculates 64-bit unseeded variant of XXH3 hash of `input.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits ( XXH_NOESCAPE const void * input , size_t length )
```

**Result:** The calculated 64-bit XXH3 hash value.

**Call shape [`XXH3_64bits`](../hash.lm2#L1873):**

```lm2
hash\xxhash_modern\XXH3_64bits(input_input input_length)
```

<details>
<summary>Details from the library documentation</summary>

pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

note:
This is equivalent to `XXH3_64bits_withSeed`() with a seed of `0`, however
it may have slightly better performance due to constant propagation of the
defaults.

see:
XXH3_64bits_withSeed(), XXH3_64bits_withSecret(): other seeding variants
see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:6469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6469) · [LMX adapter: hash.lm2:1864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1864)

Source: [xxhash.h:1127](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1127) · [LMX adapter: hash.lm2:1864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1864) · [xxhash.h:1149](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1149) · [LMX adapter: hash.lm2:1864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1864)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1149 (xxhash_modern: XXH3_64bits)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1149) · [LMX adapter: hash.lm2:1864](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1864)


<a id="method-capi_51e31110af40536b"></a>
## `XXH3_64bits_digest`

Returns the calculated XXH3 64-bit hash value from an `XXH3_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH3_state_t` | The state struct to calculate the hash from. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )
```

**Result:** The calculated XXH3 64-bit hash value from that state.

**Call shape [`XXH3_64bits_digest`](../hash.lm2#L2712):**

```lm2
hash\xxhash_modern\XXH3_64bits_digest(input_statePtr)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
Calling XXH3_64bits_digest() will not affect `statePtr`, so you can update,
digest, and update again.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:6877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6877) · [LMX adapter: hash.lm2:2705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2705)

Source: [xxhash.h:1342](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1342) · [LMX adapter: hash.lm2:2705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2705) · [xxhash.h:1358](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1358) · [LMX adapter: hash.lm2:2705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2705)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1358 (xxhash_modern: XXH3_64bits_digest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1358) · [LMX adapter: hash.lm2:2705](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2705)


<a id="method-capi_e9ee42fa35beceed"></a>
## `XXH3_64bits_internal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | 64-bit seed selecting this hash's initial mixing values. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `f_hashLong` | `XXH3_hashLong64_f` | Implementation callback used to hash long inputs into a 64-bit result. † |

**LMX result type:** `XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_64bits_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong64_f f_hashLong )
```

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Call shape [`XXH3_64bits_internal`](../hash.lm2#L1281):**

```lm2
hash\xxhash_modern\XXH3_64bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hashLong)
```

**Implementation in header:** [xxhash.h:6444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6444) · [LMX adapter: hash.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1265)

Source: [xxhash.h:6444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6444) · [LMX adapter: hash.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1265)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6444 (xxhash_modern: XXH3_64bits_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6444) · [LMX adapter: hash.lm2:1265](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1265)


<a id="method-capi_e1a146a1d437ea73"></a>
## `XXH3_64bits_reset`

Resets an `XXH3_state_t` to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_64bits_reset`](../hash.lm2#L2677):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset(input_statePtr)
```

<a id="worked-capi_e1a146a1d437ea73"></a>
**LMX example · `XXH3_64bits_reset`**

Collect the inputs of `XXH3_64bits_reset` in one method description.

```lm2
ReadXXH364bitsReset:
    statePtr :@hash\xxhash_modern\XXH_NOESCAPE_XXH3_state_t
    return: hash\xxhash_modern\XXH_errorcode
    run:
        return: hash\xxhash_modern\XXH3_64bits_reset(statePtr)
```

Calling `run` yields a `XXH_errorcode` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
- This function resets `statePtr` and generate a secret with default parameters.
- Call this function before `XXH3_64bits_update`().
- Digest will be equivalent to `XXH3_64bits()`.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:6637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6637) · [LMX adapter: hash.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2663)

Source: [xxhash.h:1250](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1250) · [LMX adapter: hash.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2663) · [xxhash.h:1269](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1269) · [LMX adapter: hash.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2663)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1269 (xxhash_modern: XXH3_64bits_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1269) · [LMX adapter: hash.lm2:2663](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2663)


<a id="method-capi_9d193616e3617606"></a>
## `XXH3_64bits_reset_withSecret`

Resets an `XXH3_state_t` with secret data to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |
| `secret` | `@XXH_NOESCAPE_const_void` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecret ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_64bits_reset_withSecret`](../hash.lm2#L1747):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecret(input_statePtr input_secret input_secretSize)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
`secret` is referenced, it _must outlive_ the hash streaming session.

Similar to one-shot API, `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`,
and the quality of produced hash values depends on secret's entropy
(secret's content should look like a bunch of random bytes).
When in doubt about the randomness of a candidate `secret`,
consider employing `XXH3_generateSecret()` instead (see below).

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:6646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6646) · [LMX adapter: hash.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)

Source: [xxhash.h:1293](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1293) · [LMX adapter: hash.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723) · [xxhash.h:1317](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1317) · [LMX adapter: hash.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1317 (xxhash_modern: XXH3_64bits_reset_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1317) · [LMX adapter: hash.lm2:1723](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1723)


<a id="method-capi_9ee0059ba486dbb0"></a>
## `XXH3_64bits_reset_withSecretandSeed`

Resets an `XXH3_state_t` with secret data to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | A pointer to an `XXH3_state_t` allocated with `XXH3_createState`(). |
| `secret` | `@XXH_NOESCAPE_const_void` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |
| `seed64` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_64bits_reset_withSecretandSeed`](../hash.lm2#L1790):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
```

<details>
<summary>Details from the library documentation</summary>

see: XXH3_64bits_withSecretandSeed(). Contract is identical.

</details>

**Implementation in header:** [xxhash.h:6669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6669) · [LMX adapter: hash.lm2:1767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1767)

Source: [xxhash.h:2001](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2001) · [LMX adapter: hash.lm2:1767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1767) · [xxhash.h:2015](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2015) · [LMX adapter: hash.lm2:1767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1767)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2015 (xxhash_modern: XXH3_64bits_reset_withSecretandSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2015) · [LMX adapter: hash.lm2:1767](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1767)


<a id="method-capi_7275c9571c507885"></a>
## `XXH3_64bits_reset_withSeed`

Resets an `XXH3_state_t` with 64-bit seed to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_64bits_reset_withSeed`](../hash.lm2#L1682):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSeed(input_statePtr input_seed)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
- This function resets `statePtr` and generate a secret from `seed`.
- Call this function before `XXH3_64bits_update`().
- Digest will be equivalent to `XXH3_64bits_withSeed()`.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:6657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6657) · [LMX adapter: hash.lm2:1665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

Source: [xxhash.h:1271](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1271) · [LMX adapter: hash.lm2:1665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665) · [xxhash.h:1291](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1291) · [LMX adapter: hash.lm2:1665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1291 (xxhash_modern: XXH3_64bits_reset_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1291) · [LMX adapter: hash.lm2:1665](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1665)


<a id="method-capi_9e4f9a416fc81057"></a>
## `XXH3_64bits_update`

Consumes a block of `input` to an `XXH3_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to update. |
| `input` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_update ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH3_64bits_update`](../hash.lm2#L1719):**

```lm2
hash\xxhash_modern\XXH3_64bits_update(input_statePtr input_input input_length)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

note: Call this to incrementally consume blocks of data.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:6833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6833) · [LMX adapter: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1699)

Source: [xxhash.h:1319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1319) · [LMX adapter: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1699) · [xxhash.h:1340](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1340) · [LMX adapter: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1699)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1340 (xxhash_modern: XXH3_64bits_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1340) · [LMX adapter: hash.lm2:1699](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1699)


<a id="method-capi_31b006cbd328e87a"></a>
## `XXH3_64bits_withSecret`

Calculates 64-bit variant of XXH3 with a custom "secret".

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `len` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `secret` | `@XXH_NOESCAPE_const_void` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecret ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize )
```

**Result:** The calculated 64-bit XXH3 hash value.

**Call shape [`XXH3_64bits_withSecret`](../hash.lm2#L1966):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecret(input_data input_len input_secret input_secretSize)
```

<details>
<summary>Details from the library documentation</summary>

pre:
The memory between `data` and `data` + `len` must be valid,
readable, contiguous memory. However, if `length` is `0`, `data` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

It's possible to provide any blob of bytes as a "secret" to generate the hash. This makes it more difficult for an external actor to prepare an intentional collision. The main condition is that `secretSize` *must* be large enough (>= `XXH3_SECRET_SIZE_MIN`).

However, the quality of the secret impacts the dispersion of the hash algorithm. Therefore, the secret _must_ look like a bunch of random bytes. Avoid "trivial" or structured data such as repeated sequences or a text document.

Whenever in doubt about the "randomness" of the blob of bytes,
consider employing `XXH3_generateSecret`() instead (see below). It will generate a proper high entropy secret derived from the blob of bytes. Another advantage of using XXH3_generateSecret() is that
it guarantees that all bits within the initial blob of bytes
will impact every bit of the output.

This is not necessarily the case when using the blob of bytes directly
because, when hashing _small_ inputs, only a portion of the secret is employed.

see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:6476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6476) · [LMX adapter: hash.lm2:1953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1953)

Source: [xxhash.h:1186](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1186) · [LMX adapter: hash.lm2:1953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1953) · [xxhash.h:1218](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1218) · [LMX adapter: hash.lm2:1953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1953)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1218 (xxhash_modern: XXH3_64bits_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1218) · [LMX adapter: hash.lm2:1953](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1953)


<a id="method-capi_310372fd73f87f1f"></a>
## `XXH3_64bits_withSecretandSeed`

Calculates 64/128-bit seeded variant of XXH3 hash of `data.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `len` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `secret` | `@XXH_NOESCAPE_const_void` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably.  These variants generate hash values using either: - `seed` for "short" keys (< `XXH3_MIDSIZE_MAX` = 240 bytes) - `secret` for "large" keys (>= `XXH3_MIDSIZE_MAX`).  This generally benefits speed, compared to `_withSeed()` or `_withSecret()`. `_withSeed()` has to generate the secret on the fly for "large" keys. It's fast, but can be perceptible for "not so large" keys (< 1 KB). `_withSecret()` has to generate the masks on the fly for "small" keys, which requires more instructions than _withSeed() variants. Therefore, _withSecretandSeed variant combines the best of both worlds.  When `secret` has been generated by XXH3_generateSecret_fromSeed(), this variant produces *exactly* the same results as `_withSeed()` variant, hence offering only a pure speed benefit on "large" input, by skipping the need to regenerate the secret for every large input.  Another usage scenario is to hash the secret to a 64-bit hash value, for example with XXH3_64bits(), which then becomes the seed, and then employ both the seed and the secret in _withSecretandSeed(). On top of speed, an added benefit is that each bit in the secret has a 50% chance to swap each bit in the output, via its impact to the seed.  This is not guaranteed when using the secret directly in "small data" scenarios, because only portions of the secret are employed for small data. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecretandSeed ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_64bits_withSecretandSeed`](../hash.lm2#L1998):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecretandSeed(input_data input_len input_secret input_secretSize input_seed)
```

**Implementation in header:** [xxhash.h:6489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6489) · [LMX adapter: hash.lm2:1971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1971)

Source: [xxhash.h:1942](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1942) · [LMX adapter: hash.lm2:1971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1971) · [xxhash.h:1977](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1977) · [LMX adapter: hash.lm2:1971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1971)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1977 (xxhash_modern: XXH3_64bits_withSecretandSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1977) · [LMX adapter: hash.lm2:1971](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1971)


<a id="method-capi_01157d8d3937b2a3"></a>
## `XXH3_64bits_withSeed`

Calculates 64-bit seeded variant of XXH3 hash of `input.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSeed ( XXH_NOESCAPE const void * input , size_t length , XXH64_hash_t seed )
```

**Result:** The calculated 64-bit XXH3 hash value.

**Call shape [`XXH3_64bits_withSeed`](../hash.lm2#L1913):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSeed(input_input input_length input_seed)
```

<details>
<summary>Details from the library documentation</summary>

pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

note:
seed == 0 produces the same results as `XXH3_64bits`().

This variant generates a custom secret on the fly based on default secret
altered using the `seed` value.

While this operation is decently fast, note that it's not completely free.

see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:6483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6483) · [LMX adapter: hash.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1902)

Source: [xxhash.h:1151](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1151) · [LMX adapter: hash.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1902) · [xxhash.h:1175](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1175) · [LMX adapter: hash.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1902)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1175 (xxhash_modern: XXH3_64bits_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1175) · [LMX adapter: hash.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1902)


<a id="method-capi_009908897a03fa16"></a>
## `XXH3_accumulate_512_avx2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

**LMX result type:** `XXH_TARGET_AVX2_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_accumulate_512_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Call shape [`XXH3_accumulate_512_avx2`](../hash.lm2#L2270):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx2(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:5142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5142) · [LMX adapter: hash.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2260)

Source: [xxhash.h:5142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5142) · [LMX adapter: hash.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2260)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5142 (xxhash_modern: XXH3_accumulate_512_avx2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5142) · [LMX adapter: hash.lm2:2260](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2260)


<a id="method-capi_ff23e62f65cba257"></a>
## `XXH3_accumulate_512_avx512`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

**LMX result type:** `XXH_TARGET_AVX512_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_accumulate_512_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Call shape [`XXH3_accumulate_512_avx512`](../hash.lm2#L2284):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx512(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:5039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5039) · [LMX adapter: hash.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2274)

Source: [xxhash.h:5039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5039) · [LMX adapter: hash.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2274)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5039 (xxhash_modern: XXH3_accumulate_512_avx512)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5039) · [LMX adapter: hash.lm2:2274](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2274)


<a id="method-capi_84074c1a3f10fcbd"></a>
## `XXH3_accumulate_512_lasx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_512_lasx`](../hash.lm2#L2311):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lasx(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:5822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5822) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

Source: [xxhash.h:5822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5822) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5822 (xxhash_modern: XXH3_accumulate_512_lasx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5822) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)


<a id="method-capi_b3990102f9dfc80d"></a>
## `XXH3_accumulate_512_lsx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_512_lsx`](../hash.lm2#L2320):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lsx(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:5758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5758) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

Source: [xxhash.h:5758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5758) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5758 (xxhash_modern: XXH3_accumulate_512_lsx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5758) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)


<a id="method-capi_b90b02e689959003"></a>
## `XXH3_accumulate_512_neon`

The bulk processing loop for NEON and WASM SIMD128.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_512_neon`](../hash.lm2#L2330):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_neon(input_acc input_input input_secret)
```

<details>
<summary>Details from the library documentation</summary>

The NEON code path is actually partially scalar when running on AArch64. This
is to optimize the pipelining and can have up to 15% speedup depending on the
CPU, and it also mitigates some GCC codegen issues.

see: XXH3_NEON_LANES for configuring this and details about this optimization.

NEON's 32-bit to 64-bit long multiply takes a half vector of 32-bit
integers instead of the other platforms which mask full 64-bit vectors,
so the setup is more complicated than just shifting right.

Additionally, there is an optimization for 4 lanes at once noted below.

Since, as stated, the most optimal amount of lanes for Cortexes is 6,
there needs to be *three* versions of the accumulate operation used
for the remaining 2 lanes.

WASM's SIMD128 uses SIMDe's arm_neon.h polyfill because the intrinsics overlap
nearly perfectly.

</details>

**Implementation in header:** [xxhash.h:5391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5391) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

Source: [xxhash.h:5366](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5366) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302) · [xxhash.h:5391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5391) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5391 (xxhash_modern: XXH3_accumulate_512_neon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5391) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)


<a id="method-capi_16f86657219c14ca"></a>
## `XXH3_accumulate_512_rvv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_512_rvv`](../hash.lm2#L2339):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_rvv(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:5894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5894) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

Source: [xxhash.h:5894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5894) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5894 (xxhash_modern: XXH3_accumulate_512_rvv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5894) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)


<a id="method-capi_69c5d7cbfa131357"></a>
## `XXH3_accumulate_512_scalar`

Processes a 64 byte block of data using the scalar path.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_512_scalar`](../hash.lm2#L2349):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_scalar(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:6073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6073) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

Source: [xxhash.h:6068](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6068) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302) · [xxhash.h:6073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6073) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6073 (xxhash_modern: XXH3_accumulate_512_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6073) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)


<a id="method-capi_ee446b46233021e8"></a>
## `XXH3_accumulate_512_sse2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

**LMX result type:** `XXH_TARGET_SSE2_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_accumulate_512_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Call shape [`XXH3_accumulate_512_sse2`](../hash.lm2#L2298):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sse2(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:5248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5248) · [LMX adapter: hash.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2288)

Source: [xxhash.h:5248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5248) · [LMX adapter: hash.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2288)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5248 (xxhash_modern: XXH3_accumulate_512_sse2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5248) · [LMX adapter: hash.lm2:2288](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2288)


<a id="method-capi_486603fd17bff0c3"></a>
## `XXH3_accumulate_512_sve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_sve ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_512_sve`](../hash.lm2#L2358):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sve(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5648) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

Source: [xxhash.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5648) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5648 (xxhash_modern: XXH3_accumulate_512_sve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5648) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)


<a id="method-capi_3316b566f7ea1fc2"></a>
## `XXH3_accumulate_512_vsx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_512_vsx`](../hash.lm2#L2367):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_vsx(input_acc input_input input_secret)
```

**Implementation in header:** [xxhash.h:5578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5578) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

Source: [xxhash.h:5578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5578) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5578 (xxhash_modern: XXH3_accumulate_512_vsx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5578) · [LMX adapter: hash.lm2:2302](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2302)


<a id="method-capi_fdb288837f209c2b"></a>
## `XXH3_accumulate_sve`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `nbStripes` | `size_t` | Number of 64-byte input stripes to accumulate. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_sve ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , size_t nbStripes )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_sve`](../hash.lm2#L2497):**

```lm2
hash\xxhash_modern\XXH3_accumulate_sve(input_acc input_input input_secret input_nbStripes)
```

**Implementation in header:** [xxhash.h:5688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5688) · [LMX adapter: hash.lm2:2486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2486)

Source: [xxhash.h:5688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5688) · [LMX adapter: hash.lm2:2486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2486)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5688 (xxhash_modern: XXH3_accumulate_sve)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5688) · [LMX adapter: hash.lm2:2486](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2486)


<a id="method-capi_27070425e19cfa8f"></a>
## `XXH3_combine16`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | In/out 16-byte secret region combined with the supplied 128-bit hash. † |
| `h128` | `XXH128_hash_t` | Two-word 128-bit hash mixed into the destination secret region. † |

```c
XXH_FORCE_INLINE void XXH3_combine16 ( void * dst , XXH128_hash_t h128 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_combine16`](../hash.lm2#L2065):**

```lm2
hash\xxhash_modern\XXH3_combine16(input_dst input_h128)
```

**Implementation in header:** [xxhash.h:7451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7451) · [LMX adapter: hash.lm2:2059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2059)

Source: [xxhash.h:7451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7451) · [LMX adapter: hash.lm2:2059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2059)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7451 (xxhash_modern: XXH3_combine16)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7451) · [LMX adapter: hash.lm2:2059](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2059)


<a id="method-capi_e7984b148d43d0c5"></a>
## `XXH3_consumeStripes`

Processes a large input for XXH3_update() and XXH3_digest_long().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | Pointer to the 8 accumulator lanes |
| `nbStripesSoFarPtr` | `size_t_ptr_XXH_RESTRICT` | In/out pointer to the number of leftover stripes in the block* |
| `nbStripesPerBlock` | `size_t` | Number of stripes in a block |
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input pointer |
| `nbStripes` | `size_t` | Number of stripes to process |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Secret pointer |
| `secretLimit` | `size_t` | Offset of the last block in `secret` |
| `f_acc` | `XXH3_f_accumulate` | Pointer to an XXH3_accumulate implementation |
| `f_scramble` | `XXH3_f_scrambleAcc` | Pointer to an XXH3_scrambleAcc implementation |

**LMX result type:** `const: @xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH3_consumeStripes ( xxh_u64 * XXH_RESTRICT acc , size_t * XXH_RESTRICT nbStripesSoFarPtr , size_t nbStripesPerBlock , const xxh_u8 * XXH_RESTRICT input , size_t nbStripes , const xxh_u8 * XXH_RESTRICT secret , size_t secretLimit , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Result:** Pointer past the end of `input` after processing

**Call shape [`XXH3_consumeStripes`](../hash.lm2#L2548):**

```lm2
hash\xxhash_modern\XXH3_consumeStripes(input_acc input_nbStripesSoFarPtr input_nbStripesPerBlock input_input input_nbStripes input_secret input_secretLimit input_f_acc input_f_scramble)
```

<details>
<summary>Details from the library documentation</summary>

Unlike XXH3_hashLong_internal_loop(), this can process data that overlaps a block.

</details>

**Implementation in header:** [xxhash.h:6697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6697) · [LMX adapter: hash.lm2:2525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2525)

Source: [xxhash.h:6679](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6679) · [LMX adapter: hash.lm2:2525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2525) · [xxhash.h:6697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6697) · [LMX adapter: hash.lm2:2525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2525)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6697 (xxhash_modern: XXH3_consumeStripes)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6697) · [LMX adapter: hash.lm2:2525](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2525)


<a id="method-capi_4653973ef0bd52e4"></a>
## `XXH3_copyState`

Copies one `XXH3_state_t` to another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst_state` | `@XXH_NOESCAPE_XXH3_state_t` | The state to copy to. |
| `src_state` | `@XXH_NOESCAPE_const_XXH3_state_t` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH3_copyState ( XXH_NOESCAPE XXH3_state_t * dst_state , XXH_NOESCAPE const XXH3_state_t * src_state )
```

**Native result:** `void`.

**Call shape [`XXH3_copyState`](../hash.lm2#L1694):**

```lm2
hash\xxhash_modern\XXH3_copyState(input_dst_state input_src_state)
```

<details>
<summary>Details from the library documentation</summary>

dst_state and `src_state` must not be `NULL` and must not overlap.

pre:

</details>

**Implementation in header:** [xxhash.h:6603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6603) · [LMX adapter: hash.lm2:1687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1687)

Source: [xxhash.h:1240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1240) · [LMX adapter: hash.lm2:1687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1687) · [xxhash.h:1248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1248) · [LMX adapter: hash.lm2:1687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1687)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1248 (xxhash_modern: XXH3_copyState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1248) · [LMX adapter: hash.lm2:1687](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1687)


<a id="method-capi_1a9533d99101ec50"></a>
## `XXH3_createState`

### Arguments

No arguments.

**LMX result type:** `@XXH_MALLOCF_XXH3_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH3_state_t * XXH3_createState ( void )
```

**Native result:** `XXH_MALLOCF XXH3_state_t *`.

**Call shape [`XXH3_createState`](../hash.lm2#L2614):**

```lm2
hash\xxhash_modern\XXH3_createState()
```

**Implementation in header:** [xxhash.h:6575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6575) · [LMX adapter: hash.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2609)

Source: [xxhash.h:1237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1237) · [LMX adapter: hash.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2609)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1237 (xxhash_modern: XXH3_createState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1237) · [LMX adapter: hash.lm2:2609](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2609)


<a id="method-capi_3a591be4f0b84629"></a>
## `XXH3_digest_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `@XXH64_hash_t` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `state` | `const: @XXH3_state_t` | Streaming XXH3 state containing accumulators, buffered input, total byte count and secret selection. † |
| `secret` | `const: @uchar` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_digest_long ( XXH64_hash_t * acc , const XXH3_state_t * state , const unsigned char * secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_digest_long`](../hash.lm2#L1648):**

```lm2
hash\xxhash_modern\XXH3_digest_long(input_acc input_state input_secret)
```

**Implementation in header:** [xxhash.h:6840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6840) · [LMX adapter: hash.lm2:1638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1638)

Source: [xxhash.h:6840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6840) · [LMX adapter: hash.lm2:1638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1638)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6840 (xxhash_modern: XXH3_digest_long)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6840) · [LMX adapter: hash.lm2:1638](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1638)


<a id="method-capi_06463f115aee73fc"></a>
## `XXH3_freeState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH3_state_t` | A pointer to an `XXH3_state_t` allocated with `XXH3_createState`(). |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_freeState ( XXH3_state_t * statePtr )
```

**Native result:** `XXH_errorcode`.

**Call shape [`XXH3_freeState`](../hash.lm2#L2646):**

```lm2
hash\xxhash_modern\XXH3_freeState(input_statePtr)
```

**Implementation in header:** [xxhash.h:6595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6595) · [LMX adapter: hash.lm2:2641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2641)

Source: [xxhash.h:1238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1238) · [LMX adapter: hash.lm2:2641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2641) · [xxhash.h:6587](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6587) · [LMX adapter: hash.lm2:2641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2641)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1238 (xxhash_modern: XXH3_freeState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1238) · [LMX adapter: hash.lm2:2641](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2641)


<a id="method-capi_8cc758caf46133f6"></a>
## `XXH3_generateSecret`

Derive a high-entropy secret from any user-defined content, named customSeed.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `secretBuffer` | `@XXH_NOESCAPE_void` | A writable buffer for derived high-entropy secret data. |
| `secretSize` | `size_t` | Size of secretBuffer, in bytes.  Must be >= XXH3_SECRET_SIZE_MIN. |
| `customSeed` | `@XXH_NOESCAPE_const_void` | A user-defined content. |
| `customSeedSize` | `size_t` | Size of customSeed, in bytes. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_generateSecret ( XXH_NOESCAPE void * secretBuffer , size_t secretSize , XXH_NOESCAPE const void * customSeed , size_t customSeedSize )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

The generated secret can be used in combination with `*_withSecret()` functions.
The `_withSecret()` variants are useful to provide a higher level of protection
than 64-bit seed, as it becomes much more difficult for an external actor to
guess how to impact the calculation logic.

The function accepts as input a custom seed of any length and any content,
and derives from it a high-entropy secret of length `secretSize` into an
already allocated buffer `secretBuffer.`

The generated secret can then be used with any `*_withSecret()` variant.
The functions `XXH3_128bits_withSecret`(), `XXH3_64bits_withSecret`(),

**Upstream example:**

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

**Call shape [`XXH3_generateSecret`](../hash.lm2#L2054):**

```lm2
hash\xxhash_modern\XXH3_generateSecret(input_secretBuffer input_secretSize input_customSeed input_customSeedSize)
```

<a id="worked-capi_8cc758caf46133f6"></a>
**LMX example · `XXH3_generateSecret`**

Collect the inputs of `XXH3_generateSecret` in one method description.

```lm2
ReadXXH3GenerateSecret:
    secretBuffer :@hash\xxhash_modern\XXH_NOESCAPE_void
    secretSize :size_t
    customSeed :@hash\xxhash_modern\XXH_NOESCAPE_const_void
    customSeedSize :size_t
    return: hash\xxhash_modern\XXH_errorcode
    run:
        return: hash\xxhash_modern\XXH3_generateSecret(secretBuffer secretSize customSeed customSeedSize)
```

Calling `run` yields a `XXH_errorcode` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

XXH3_128bits_reset_withSecret() and `XXH3_64bits_reset_withSecret`()
are part of this list. They all accept a `secret` parameter
which must be large enough for implementation reasons (>= `XXH3_SECRET_SIZE_MIN`)
_and_ feature very high entropy (consist of random-looking bytes).
These conditions can be a high bar to meet, so `XXH3_generateSecret`() can
be employed to ensure proper quality.

customSeed can be anything. It can have any size, even small ones,
and its content can be anything, even "poor entropy" sources such as a bunch
of zeroes. The resulting `secret` will nonetheless provide all required qualities.

pre:
- `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`
- When `customSeedSize` > 0, supplying NULL as customSeed is undefined behavior.

Example code:

</details>

**Implementation in header:** [xxhash.h:7459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7459) · [LMX adapter: hash.lm2:2035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2035)

Source: [xxhash.h:1837](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1837) · [LMX adapter: hash.lm2:2035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2035) · [xxhash.h:1895](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1895) · [LMX adapter: hash.lm2:2035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2035)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1895 (xxhash_modern: XXH3_generateSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1895) · [LMX adapter: hash.lm2:2035](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2035)


<a id="method-capi_5022c866a9fdd82d"></a>
## `XXH3_generateSecret_fromSeed`

Generate the same secret as the _withSeed() variants.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `secretBuffer` | `@XXH_NOESCAPE_void` | A writable buffer of `XXH3_SECRET_DEFAULT_SIZE` bytes |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably.  The generated secret can be used in combination with `*_withSecret()` and `_withSecretandSeed()` variants.  Example C++ `std::string` hash class: |

```c
XXH_PUBLIC_API void XXH3_generateSecret_fromSeed ( XXH_NOESCAPE void * secretBuffer , XXH64_hash_t seed )
```

**Native result:** `void`.

**Upstream example:**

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

**Call shape [`XXH3_generateSecret_fromSeed`](../hash.lm2#L2030):**

```lm2
hash\xxhash_modern\XXH3_generateSecret_fromSeed(input_secretBuffer input_seed)
```

**Implementation in header:** [xxhash.h:7504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7504) · [LMX adapter: hash.lm2:2022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2022)

Source: [xxhash.h:1897](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1897) · [LMX adapter: hash.lm2:2022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2022) · [xxhash.h:1935](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1935) · [LMX adapter: hash.lm2:2022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2022)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1935 (xxhash_modern: XXH3_generateSecret_fromSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1935) · [LMX adapter: hash.lm2:2022](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2022)


<a id="method-capi_02d8281e49532d2b"></a>
## `XXH3_hashLong_128b_default`

It's important for performance that XXH3_hashLong() is not inlined.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | Compatibility argument ignored by this variant, which uses the built-in default secret. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Compatibility argument ignored by this variant, which uses the built-in default secret. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_hashLong_128b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_hashLong_128b_default`](../hash.lm2#L1260):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_default(input_input input_len input_seed64 input_secret input_secretLen)
```

**Implementation in header:** [xxhash.h:7208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7208) · [LMX adapter: hash.lm2:1245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1245)

Source: [xxhash.h:7204](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7204) · [LMX adapter: hash.lm2:1245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1245) · [xxhash.h:7208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7208) · [LMX adapter: hash.lm2:1245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1245)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7208 (xxhash_modern: XXH3_hashLong_128b_default)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7208) · [LMX adapter: hash.lm2:1245](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1245)


<a id="method-capi_fcd11e7c70ed856a"></a>
## `XXH3_hashLong_128b_internal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretSize` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `f_acc` | `XXH3_f_accumulate` | Selected scalar or vectorized implementation for accumulating input stripes. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Selected implementation for scrambling the accumulator lanes between blocks. † |

**LMX result type:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_internal ( const void * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape [`XXH3_hashLong_128b_internal`](../hash.lm2#L1386):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

**Implementation in header:** [xxhash.h:7189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7189) · [LMX adapter: hash.lm2:1370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1370)

Source: [xxhash.h:7189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7189) · [LMX adapter: hash.lm2:1370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1370)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7189 (xxhash_modern: XXH3_hashLong_128b_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7189) · [LMX adapter: hash.lm2:1370](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1370)


<a id="method-capi_7f263453e6c959d1"></a>
## `XXH3_hashLong_128b_withSecret`

It's important for performance to pass `secretLen` (when it's static) to the compiler, so that it can properly optimize the vectorized loop.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | Compatibility seed argument ignored by this custom-secret variant. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |

**LMX result type:** `XXH128_hash_t`.

```c
XXH3_WITH_SECRET_INLINE XXH128_hash_t XXH3_hashLong_128b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

**Native result:** `XXH3_WITH_SECRET_INLINE XXH128_hash_t`.

**Call shape [`XXH3_hashLong_128b_withSecret`](../hash.lm2#L1241):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
```

<details>
<summary>Details from the library documentation</summary>

When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE
breaks -Og, this is XXH_NO_INLINE.

</details>

**Implementation in header:** [xxhash.h:7225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7225) · [LMX adapter: hash.lm2:1225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1225)

Source: [xxhash.h:7217](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7217) · [LMX adapter: hash.lm2:1225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1225) · [xxhash.h:7225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7225) · [LMX adapter: hash.lm2:1225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1225)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7225 (xxhash_modern: XXH3_hashLong_128b_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7225) · [LMX adapter: hash.lm2:1225](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1225)


<a id="method-capi_3fb5303517e81f0f"></a>
## `XXH3_hashLong_128b_withSeed`

It's important for performance that XXH3_hashLong is not inlined.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | 64-bit seed selecting this hash's initial mixing values. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Compatibility argument ignored because this variant derives a secret from its seed. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |

**LMX result type:** `XXH128_hash_t`.

```c
XXH_NO_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

**Native result:** `XXH_NO_INLINE XXH128_hash_t`.

**Call shape [`XXH3_hashLong_128b_withSeed`](../hash.lm2#L1490):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input_input input_len input_seed64 input_secret input_secretLen)
```

**Implementation in header:** [xxhash.h:7256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7256) · [LMX adapter: hash.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1475)

Source: [xxhash.h:7252](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7252) · [LMX adapter: hash.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1475) · [xxhash.h:7256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7256) · [LMX adapter: hash.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1475)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7256 (xxhash_modern: XXH3_hashLong_128b_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7256) · [LMX adapter: hash.lm2:1475](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1475)


<a id="method-capi_4ea75fb72662fd0d"></a>
## `XXH3_hashLong_128b_withSeed_internal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | 64-bit seed selecting this hash's initial mixing values. † |
| `f_acc` | `XXH3_f_accumulate` | Selected scalar or vectorized implementation for accumulating input stripes. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Selected implementation for scrambling the accumulator lanes between blocks. † |
| `f_initSec` | `XXH3_f_initCustomSecret` | Selected implementation for deriving a custom secret from the seed. † |

**LMX result type:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape [`XXH3_hashLong_128b_withSeed_internal`](../hash.lm2#L1220):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input_input input_len input_seed64 input_f_acc input_f_scramble input_f_initSec)
```

**Implementation in header:** [xxhash.h:7235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7235) · [LMX adapter: hash.lm2:1205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1205)

Source: [xxhash.h:7235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7235) · [LMX adapter: hash.lm2:1205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1205)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7235 (xxhash_modern: XXH3_hashLong_128b_withSeed_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7235) · [LMX adapter: hash.lm2:1205](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1205)


<a id="method-capi_0846ae7fdf1b4dcf"></a>
## `XXH3_hashLong_64b_default`

It's preferable for performance that XXH3_hashLong is not inlined, as it results in a smaller function for small data, easier to the instruction cache. Note that inside this no_inline function, we do inline the internal loop, and provide a statically defined secret size to allow optimization of vector loop.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | Compatibility argument ignored by this variant, which uses the built-in default secret. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Compatibility argument ignored by this variant, which uses the built-in default secret. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_hashLong_64b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_default`](../hash.lm2#L1325):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_default(input_input input_len input_seed64 input_secret input_secretLen)
```

**Implementation in header:** [xxhash.h:6389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6389) · [LMX adapter: hash.lm2:1308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1308)

Source: [xxhash.h:6382](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6382) · [LMX adapter: hash.lm2:1308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1308) · [xxhash.h:6389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6389) · [LMX adapter: hash.lm2:1308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1308)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6389 (xxhash_modern: XXH3_hashLong_64b_default)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6389) · [LMX adapter: hash.lm2:1308](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1308)


<a id="method-capi_19518f19c39acde7"></a>
## `XXH3_hashLong_64b_internal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretSize` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `f_acc` | `XXH3_f_accumulate` | Selected scalar or vectorized implementation for accumulating input stripes. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Selected implementation for scrambling the accumulator lanes between blocks. † |

**LMX result type:** `XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_internal ( const void * XXH_RESTRICT input , size_t len , const void * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_internal`](../hash.lm2#L1365):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

**Implementation in header:** [xxhash.h:6352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6352) · [LMX adapter: hash.lm2:1349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1349)

Source: [xxhash.h:6352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6352) · [LMX adapter: hash.lm2:1349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1349)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6352 (xxhash_modern: XXH3_hashLong_64b_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6352) · [LMX adapter: hash.lm2:1349](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1349)


<a id="method-capi_76e4fd68840a20c2"></a>
## `XXH3_hashLong_64b_withSecret`

It's important for performance to transmit secret's size (when it's static) so that the compiler can properly optimize the vectorized loop. This makes a big performance difference for "medium" keys (<1 KB) when using AVX instruction set. When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE breaks -Og, this is XXH_NO_INLINE.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | Compatibility seed argument ignored by this custom-secret variant. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |

**LMX result type:** `XXH64_hash_t`.

```c
XXH3_WITH_SECRET_INLINE XXH64_hash_t XXH3_hashLong_64b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

**Native result:** `XXH3_WITH_SECRET_INLINE XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_withSecret`](../hash.lm2#L1304):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
```

**Implementation in header:** [xxhash.h:6375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6375) · [LMX adapter: hash.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1286)

Source: [xxhash.h:6367](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6367) · [LMX adapter: hash.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1286) · [xxhash.h:6375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6375) · [LMX adapter: hash.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1286)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6375 (xxhash_modern: XXH3_hashLong_64b_withSecret)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6375) · [LMX adapter: hash.lm2:1286](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1286)


<a id="method-capi_4dde472568b38433"></a>
## `XXH3_hashLong_64b_withSeed`

It's important for performance that XXH3_hashLong is not inlined.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Compatibility argument ignored because this variant derives a secret from its seed. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |

**LMX result type:** `XXH64_hash_t`.

```c
XXH_NO_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

**Native result:** `XXH_NO_INLINE XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_withSeed`](../hash.lm2#L1344):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input_input input_len input_seed input_secret input_secretLen)
```

**Implementation in header:** [xxhash.h:6431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6431) · [LMX adapter: hash.lm2:1329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1329)

Source: [xxhash.h:6427](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6427) · [LMX adapter: hash.lm2:1329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1329) · [xxhash.h:6431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6431) · [LMX adapter: hash.lm2:1329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1329)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6431 (xxhash_modern: XXH3_hashLong_64b_withSeed)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6431) · [LMX adapter: hash.lm2:1329](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1329)


<a id="method-capi_7f1d4dd4cfe24ed5"></a>
## `XXH3_hashLong_64b_withSeed_internal`

Generate a custom key based on alteration of default XXH3_kSecret with the seed, and then use this key for long mode hashing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |
| `f_acc` | `XXH3_f_accumulate` | Selected scalar or vectorized implementation for accumulating input stripes. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Selected implementation for scrambling the accumulator lanes between blocks. † |
| `f_initSec` | `XXH3_f_initCustomSecret` | Selected implementation for deriving a custom secret from the seed. † |

**LMX result type:** `XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed_internal ( const void * input , size_t len , XXH64_hash_t seed , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_withSeed_internal`](../hash.lm2#L1449):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input_input input_len input_seed input_f_acc input_f_scramble input_f_initSec)
```

<details>
<summary>Details from the library documentation</summary>

This operation is decently fast but nonetheless costs a little bit of time.
Try to avoid it whenever possible (typically when seed==0).

It's important for performance that XXH3_hashLong is not inlined. Not sure
why (uop cache maybe?), but the difference is large and easily measurable.

</details>

**Implementation in header:** [xxhash.h:6408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6408) · [LMX adapter: hash.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1432)

Source: [xxhash.h:6396](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6396) · [LMX adapter: hash.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1432) · [xxhash.h:6408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6408) · [LMX adapter: hash.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1432)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6408 (xxhash_modern: XXH3_hashLong_64b_withSeed_internal)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6408) · [LMX adapter: hash.lm2:1432](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1432)


<a id="method-capi_524586ba69016a24"></a>
## `XXH3_hashLong_internal_loop`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretSize` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `f_acc` | `XXH3_f_accumulate` | Selected scalar or vectorized implementation for accumulating input stripes. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Selected implementation for scrambling the accumulator lanes between blocks. † |

```c
XXH_FORCE_INLINE void XXH3_hashLong_internal_loop ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_hashLong_internal_loop`](../hash.lm2#L2520):**

```lm2
hash\xxhash_modern\XXH3_hashLong_internal_loop(input_acc input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

**Implementation in header:** [xxhash.h:6272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6272) · [LMX adapter: hash.lm2:2502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2502)

Source: [xxhash.h:6272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6272) · [LMX adapter: hash.lm2:2502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2502)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6272 (xxhash_modern: XXH3_hashLong_internal_loop)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6272) · [LMX adapter: hash.lm2:2502](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2502)


<a id="method-capi_2c812dbc84f99651"></a>
## `XXH3_initCustomSecret_avx2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Destination for the seed-derived secret bytes used by XXH3. † |
| `seed64` | `xxh_u64` | 64-bit seed selecting this hash's initial mixing values. † |

**LMX result type:** `XXH_TARGET_AVX2_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_initCustomSecret_avx2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Call shape [`XXH3_initCustomSecret_avx2`](../hash.lm2#L2411):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx2(input_customSecret input_seed64)
```

**Implementation in header:** [xxhash.h:5205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5205) · [LMX adapter: hash.lm2:2404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2404)

Source: [xxhash.h:5205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5205) · [LMX adapter: hash.lm2:2404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2404)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5205 (xxhash_modern: XXH3_initCustomSecret_avx2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5205) · [LMX adapter: hash.lm2:2404](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2404)


<a id="method-capi_1033cd4bc5d1d922"></a>
## `XXH3_initCustomSecret_avx512`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Destination for the seed-derived secret bytes used by XXH3. † |
| `seed64` | `xxh_u64` | 64-bit seed selecting this hash's initial mixing values. † |

**LMX result type:** `XXH_TARGET_AVX512_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_initCustomSecret_avx512 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Call shape [`XXH3_initCustomSecret_avx512`](../hash.lm2#L2422):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx512(input_customSecret input_seed64)
```

**Implementation in header:** [xxhash.h:5112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5112) · [LMX adapter: hash.lm2:2415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2415)

Source: [xxhash.h:5112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5112) · [LMX adapter: hash.lm2:2415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2415)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5112 (xxhash_modern: XXH3_initCustomSecret_avx512)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5112) · [LMX adapter: hash.lm2:2415](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2415)


<a id="method-capi_77b97ff98d564099"></a>
## `XXH3_initCustomSecret_rvv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Destination for the seed-derived secret bytes used by XXH3. † |
| `seed64` | `xxh_u64` | 64-bit seed selecting this hash's initial mixing values. † |

```c
XXH_FORCE_INLINE void XXH3_initCustomSecret_rvv ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_initCustomSecret_rvv`](../hash.lm2#L2443):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_rvv(input_customSecret input_seed64)
```

**Implementation in header:** [xxhash.h:5969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5969) · [LMX adapter: hash.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2437)

Source: [xxhash.h:5969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5969) · [LMX adapter: hash.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2437)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5969 (xxhash_modern: XXH3_initCustomSecret_rvv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5969) · [LMX adapter: hash.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2437)


<a id="method-capi_44822593dd8f2a21"></a>
## `XXH3_initCustomSecret_scalar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Destination for the seed-derived secret bytes used by XXH3. † |
| `seed64` | `xxh_u64` | 64-bit seed selecting this hash's initial mixing values. † |

```c
XXH_FORCE_INLINE void XXH3_initCustomSecret_scalar ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_initCustomSecret_scalar`](../hash.lm2#L2449):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_scalar(input_customSecret input_seed64)
```

**Implementation in header:** [xxhash.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6131) · [LMX adapter: hash.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2437)

Source: [xxhash.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6131) · [LMX adapter: hash.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2437)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6131 (xxhash_modern: XXH3_initCustomSecret_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6131) · [LMX adapter: hash.lm2:2437](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2437)


<a id="method-capi_ff8234e5a59128ac"></a>
## `XXH3_initCustomSecret_sse2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `customSecret` | `void_ptr_XXH_RESTRICT` | Destination for the seed-derived secret bytes used by XXH3. † |
| `seed64` | `xxh_u64` | 64-bit seed selecting this hash's initial mixing values. † |

**LMX result type:** `XXH_TARGET_SSE2_void`.

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_initCustomSecret_sse2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Call shape [`XXH3_initCustomSecret_sse2`](../hash.lm2#L2433):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_sse2(input_customSecret input_seed64)
```

**Implementation in header:** [xxhash.h:5312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5312) · [LMX adapter: hash.lm2:2426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2426)

Source: [xxhash.h:5312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5312) · [LMX adapter: hash.lm2:2426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2426)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5312 (xxhash_modern: XXH3_initCustomSecret_sse2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5312) · [LMX adapter: hash.lm2:2426](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2426)


<a id="method-capi_7dd0123d5a75a41e"></a>
## `XXH3_len_0to16_128b`

Assumption: `secret` size is >= XXH3_SECRET_SIZE_MIN

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_0to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_0to16_128b`](../hash.lm2#L2093):**

```lm2
hash\xxhash_modern\XXH3_len_0to16_128b(input_input input_len input_secret input_seed)
```

**Implementation in header:** [xxhash.h:7045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7045) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)

Source: [xxhash.h:7041](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7041) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081) · [xxhash.h:7045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7045) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7045 (xxhash_modern: XXH3_len_0to16_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7045) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)


<a id="method-capi_1bb641face33291c"></a>
## `XXH3_len_0to16_64b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_0to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_0to16_64b`](../hash.lm2#L2135):**

```lm2
hash\xxhash_modern\XXH3_len_0to16_64b(input_input input_len input_secret input_seed)
```

**Implementation in header:** [xxhash.h:4741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4741) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)

Source: [xxhash.h:4741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4741) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4741 (xxhash_modern: XXH3_len_0to16_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4741) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)


<a id="method-capi_ee8fec7c4c35458e"></a>
## `XXH3_len_129to240_128b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretSize` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_len_129to240_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_129to240_128b`](../hash.lm2#L1540):**

```lm2
hash\xxhash_modern\XXH3_len_129to240_128b(input_input input_len input_secret input_secretSize input_seed)
```

**Implementation in header:** [xxhash.h:7120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7120) · [LMX adapter: hash.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1526)

Source: [xxhash.h:7120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7120) · [LMX adapter: hash.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7120 (xxhash_modern: XXH3_len_129to240_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7120) · [LMX adapter: hash.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1526)


<a id="method-capi_83f58f6ceabf9915"></a>
## `XXH3_len_129to240_64b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretSize` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_len_129to240_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_129to240_64b`](../hash.lm2#L1568):**

```lm2
hash\xxhash_modern\XXH3_len_129to240_64b(input_input input_len input_secret input_secretSize input_seed)
```

**Implementation in header:** [xxhash.h:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4876) · [LMX adapter: hash.lm2:1554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1554)

Source: [xxhash.h:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4876) · [LMX adapter: hash.lm2:1554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1554)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4876 (xxhash_modern: XXH3_len_129to240_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4876) · [LMX adapter: hash.lm2:1554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1554)


<a id="method-capi_14073a38494508fb"></a>
## `XXH3_len_17to128_128b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretSize` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_17to128_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_17to128_128b`](../hash.lm2#L1550):**

```lm2
hash\xxhash_modern\XXH3_len_17to128_128b(input_input input_len input_secret input_secretSize input_seed)
```

**Implementation in header:** [xxhash.h:7076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7076) · [LMX adapter: hash.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1526)

Source: [xxhash.h:7076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7076) · [LMX adapter: hash.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1526)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:7076 (xxhash_modern: XXH3_len_17to128_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7076) · [LMX adapter: hash.lm2:1526](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1526)


<a id="method-capi_678646b6106d5e10"></a>
## `XXH3_len_17to128_64b`

For mid range keys, XXH3 uses a Mum-hash variant.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `secretSize` | `size_t` | Length or extent of the data referenced by `secret`. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_17to128_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_17to128_64b`](../hash.lm2#L1579):**

```lm2
hash\xxhash_modern\XXH3_len_17to128_64b(input_input input_len input_secret input_secretSize input_seed)
```

**Implementation in header:** [xxhash.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4840) · [LMX adapter: hash.lm2:1554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1554)

Source: [xxhash.h:4838](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4838) · [LMX adapter: hash.lm2:1554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1554) · [xxhash.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4840) · [LMX adapter: hash.lm2:1554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1554)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4840 (xxhash_modern: XXH3_len_17to128_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4840) · [LMX adapter: hash.lm2:1554](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1554)


<a id="method-capi_88193e53ee1f0912"></a>
## `XXH3_len_1to3_128b`

========================================== XXH3 128 bits (a.k.a XXH128) ========================================== XXH3's 128-bit variant has better mixing and strength than the 64-bit variant, even without counting the significantly larger output size.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_1to3_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_1to3_128b`](../hash.lm2#L2104):**

```lm2
hash\xxhash_modern\XXH3_len_1to3_128b(input_input input_len input_secret input_seed)
```

<details>
<summary>Details from the library documentation</summary>

For example, extra steps are taken to mitigate the seed-dependent collisions
in 17-240 byte inputs (See XXH3_mix16B and XXH128_mix32B). Note that these
steps only mitigate, they do not eliminate the issue: see the DISCLAIMER
above XXH3_mix16B() for the cases that get through.

This strength naturally comes at the cost of some speed, especially on short
lengths. Note that longer hashes are about as fast as the 64-bit version
due to it using only a slight modification of the 64-bit loop.

XXH128 is also more oriented towards 64-bit machines. It is still extremely
fast for a _128-bit_ hash on 32-bit (it usually clears XXH64).

</details>

**Implementation in header:** [xxhash.h:6914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6914) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)

Source: [xxhash.h:6894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6894) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081) · [xxhash.h:6914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6914) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6914 (xxhash_modern: XXH3_len_1to3_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6914) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)


<a id="method-capi_cde1f4dee991ba72"></a>
## `XXH3_len_1to3_64b`

At very short lengths, there isn't enough input to fully hide secrets, or use the entire secret.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_1to3_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_1to3_64b`](../hash.lm2#L2144):**

```lm2
hash\xxhash_modern\XXH3_len_1to3_64b(input_input input_len input_secret input_seed)
```

<details>
<summary>Details from the library documentation</summary>

There is also only a limited amount of mixing we can do before significantly
impacting performance.

Therefore, we use different sections of the secret and always mix two secret
samples with an XOR. This should have no effect on performance on the
seedless or withSeed variants because everything _should_ be constant folded
by modern compilers.

The XOR mixing hides individual parts of the secret and increases entropy.

This adds an extra layer of strength for custom secrets.

</details>

**Implementation in header:** [xxhash.h:4686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4686) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)

Source: [xxhash.h:4669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4669) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124) · [xxhash.h:4686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4686) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4686 (xxhash_modern: XXH3_len_1to3_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4686) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)


<a id="method-capi_437281d0da59dca0"></a>
## `XXH3_len_4to8_128b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_4to8_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_4to8_128b`](../hash.lm2#L2112):**

```lm2
hash\xxhash_modern\XXH3_len_4to8_128b(input_input input_len input_secret input_seed)
```

**Implementation in header:** [xxhash.h:6943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6943) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)

Source: [xxhash.h:6943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6943) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6943 (xxhash_modern: XXH3_len_4to8_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6943) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)


<a id="method-capi_561892d5a185d67b"></a>
## `XXH3_len_4to8_64b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_4to8_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_4to8_64b`](../hash.lm2#L2152):**

```lm2
hash\xxhash_modern\XXH3_len_4to8_64b(input_input input_len input_secret input_seed)
```

**Implementation in header:** [xxhash.h:4708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4708) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)

Source: [xxhash.h:4708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4708) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4708 (xxhash_modern: XXH3_len_4to8_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4708) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)


<a id="method-capi_70ecacebdba8189f"></a>
## `XXH3_len_9to16_128b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_9to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_9to16_128b`](../hash.lm2#L2120):**

```lm2
hash\xxhash_modern\XXH3_len_9to16_128b(input_input input_len input_secret input_seed)
```

**Implementation in header:** [xxhash.h:6970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6970) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)

Source: [xxhash.h:6970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6970) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6970 (xxhash_modern: XXH3_len_9to16_128b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6970) · [LMX adapter: hash.lm2:2081](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2081)


<a id="method-capi_5c48a76a328d1805"></a>
## `XXH3_len_9to16_64b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `const: @xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_9to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_9to16_64b`](../hash.lm2#L2160):**

```lm2
hash\xxhash_modern\XXH3_len_9to16_64b(input_input input_len input_secret input_seed)
```

**Implementation in header:** [xxhash.h:4724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4724) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)

Source: [xxhash.h:4724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4724) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4724 (xxhash_modern: XXH3_len_9to16_64b)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4724) · [LMX adapter: hash.lm2:2124](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2124)


<a id="method-capi_0c5cf4aec90544bc"></a>
## `XXH3_mix16B`

DISCLAIMER: the mid-size code path built on XXH3_mix16B() (lengths 17 to 240) has known collision weaknesses. XXH3 is a non-cryptographic hash: collision resistance is not one of its guarantees, and the seed (or custom secret) only makes intentional collisions *harder*, it is not a security boundary. These weaknesses are nonetheless documented here, so that users relying on a seed for a low per-pair collision probability know what to expect.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed64` | `xxh_u64` | 64-bit seed selecting this hash's initial mixing values. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH3_mix16B ( const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH3_mix16B`](../hash.lm2#L1521):**

```lm2
hash\xxhash_modern\XXH3_mix16B(input_input input_secret input_seed64)
```

<details>
<summary>Details from the library documentation</summary>

1) XXH3_mul128_fold64() does not separate complemented multiplicands.
Modulo 2^128, and with s = a + b + 1 :
(~a) * (~b) == a*b + s - (s + 1) * 2^64
so the low half of the product gains `s` while the high half loses `s`.
Since carry chains are short, both halves happen to flip the same bits
fairly often, leaving their xor (the "fold") unchanged with probability
~2^-27, instead of the ideal 2^-64. Complementing a single multiplicand
behaves the same way.

Consequence for XXH3_64bits(): for any length in [32, 240], two messages
differing only by the complement of their first 8 (or first 16) bytes
collide with probability ~2^-27 over a uniformly random secret. The
_withSeed variant is also affected, but its collision probability depends
on the chosen pair because the 64-bit seed produces a structured secret.
A fixed pair has been measured to collide with probability ~2^-21 over
random seeds. This is an observed result, not a known upper bound.

Consequence for XXH128(): XXH128_mix32B() mixes each 16-byte chunk a
second time as a raw 64-bit sum, which normally breaks the pattern above.
But that sum is *also* invariant under complementation when
w0 + w1 == 2^64 - 1, and under that additional constraint both output
halves collide simultaneously, again with probability ~2^-27 over a
uniformly random secret. The seeded variant is also affected, and its
exact probability can similarly depend on the chosen pair.
So the 128-bit variant is _not_ immune, contrarily to what was previously
believed, and its effective margin here (2^-27 vs. an ideal 2^-128) is
even thinner than the 64-bit one.

Detailed analysis and measurements in
https://github.com/Cyan4973/xxHash/issues/1127 .

2) *seed-dependent* multicollisions, due to multiplication by zero: when one
of the two multiplicands below is zero, the whole 16-byte chunk stops
contributing to the hash, so all chunks sharing this property collide.
For random inputs, this is a 1 in 2^63 chance of 8 consecutive bytes
cancelling out, in a function invoked at most 16 times per hash, hence
essentially unreachable by accident. But it is trivially reachable by an
attacker who knows the secret (i.e. the unseeded variants). For
comparison, classic UMAC takes a 1 in 2^31 chance of 4 consecutive bytes
cancelling out the secret an arbitrary number of times (addressed for
long inputs in XXH3_accumulate_512).

None of the above can be fixed without changing XXH3_mix16B(), which would
change every hash value in the [17, 240] range, and XXH3 output values are
now frozen. Therefore, if adversarial collision resistance matters for your
use case, use a cryptographic hash or a MAC instead.

</details>

**Implementation in header:** [xxhash.h:4806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4806) · [LMX adapter: hash.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1508)

Source: [xxhash.h:4751](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4751) · [LMX adapter: hash.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1508) · [xxhash.h:4806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4806) · [LMX adapter: hash.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1508)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4806 (xxhash_modern: XXH3_mix16B)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4806) · [LMX adapter: hash.lm2:1508](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1508)


<a id="method-capi_c77c83efa63e8677"></a>
## `XXH3_mix2Accs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `const_xxh_u64_ptr_XXH_RESTRICT` | Pair of accumulator lanes combined with secret bytes. † |
| `secret` | `const_xxh_u8_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH3_mix2Accs ( const xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH3_mix2Accs`](../hash.lm2#L1503):**

```lm2
hash\xxhash_modern\XXH3_mix2Accs(input_acc input_secret)
```

**Implementation in header:** [xxhash.h:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6305) · [LMX adapter: hash.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1495)

Source: [xxhash.h:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6305) · [LMX adapter: hash.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1495)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6305 (xxhash_modern: XXH3_mix2Accs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6305) · [LMX adapter: hash.lm2:1495](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1495)


<a id="method-capi_6448734258aaab42"></a>
## `XXH3_scalarRound`

Scalar round for `XXH3_accumulate_512_scalar`().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `void_const_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `void_const_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `lane` | `size_t` | Zero-based accumulator-lane index processed by this scalar round. † |

```c
XXH_FORCE_INLINE void XXH3_scalarRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT input , void const * XXH_RESTRICT secret , size_t lane )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_scalarRound`](../hash.lm2#L2399):**

```lm2
hash\xxhash_modern\XXH3_scalarRound(input_acc input_input input_secret input_lane)
```

<details>
<summary>Details from the library documentation</summary>

This is extracted to its own function because the NEON path uses a combination
of NEON and scalar.

</details>

**Implementation in header:** [xxhash.h:6050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6050) · [LMX adapter: hash.lm2:2387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2387)

Source: [xxhash.h:6042](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6042) · [LMX adapter: hash.lm2:2387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2387) · [xxhash.h:5359](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5359) · [LMX adapter: hash.lm2:2387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2387)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5359 (xxhash_modern: XXH3_scalarRound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5359) · [LMX adapter: hash.lm2:2387](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2387)


<a id="method-capi_98ac6c434c155476"></a>
## `XXH3_scalarScrambleRound`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `void_const_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `lane` | `size_t` | Zero-based accumulator-lane index processed by this scalar round. † |

```c
XXH_FORCE_INLINE void XXH3_scalarScrambleRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT secret , size_t lane )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_scalarScrambleRound`](../hash.lm2#L2382):**

```lm2
hash\xxhash_modern\XXH3_scalarScrambleRound(input_acc input_secret input_lane)
```

**Implementation in header:** [xxhash.h:6099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6099) · [LMX adapter: hash.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2372)

Source: [xxhash.h:5363](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5363) · [LMX adapter: hash.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2372)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5363 (xxhash_modern: XXH3_scalarScrambleRound)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5363) · [LMX adapter: hash.lm2:2372](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2372)


<a id="method-capi_de4f1a92b1b8b1e1"></a>
## `XXH3_scrambleAcc_avx2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_scrambleAcc_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Call form `XXH3_scrambleAcc_avx2`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Implementation in header:** [xxhash.h:5177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5177) · [LMX description: text_hash_extra_xxhash_modern.lmx:210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-210)

Source: [xxhash.h:5177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5177) · [LMX description: text_hash_extra_xxhash_modern.lmx:210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-210)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5177 (xxhash_modern: XXH3_scrambleAcc_avx2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5177) · [LMX description: text_hash_extra_xxhash_modern.lmx:210](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-210)


<a id="method-capi_b727f5634931d72b"></a>
## `XXH3_scrambleAcc_avx512`

XXH3_scrambleAcc: Scrambles the accumulators to improve mixing.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_scrambleAcc_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Call form `XXH3_scrambleAcc_avx512`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

<details>
<summary>Details from the library documentation</summary>

Multiplication isn't perfect, as explained by Google in HighwayHash:

// Multiplication mixes/scrambles bytes 0-7 of the 64-bit result to
// varying degrees. In descending order of goodness, bytes
// 3 4 2 5 1 6 0 7 have quality 228 224 164 160 100 96 36 32.
// As expected, the upper and lower bytes are much worse.

Source: https://github.com/google/highwayhash/blob/0aaf66b/highwayhash/hh_avx2.h#L291

Since our algorithm uses a pseudorandom secret to add some variance into the
mix, we don't need to (or want to) mix as often or as much as HighwayHash does.

This isn't as tight as XXH3_accumulate, but still written in SIMD to avoid
extraction.

Both XXH3_64bits and XXH3_128bits use this subroutine.

</details>

**Implementation in header:** [xxhash.h:5089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5089) · [LMX description: text_hash_extra_xxhash_modern.lmx:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-211)

Source: [xxhash.h:5067](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5067) · [LMX description: text_hash_extra_xxhash_modern.lmx:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-211) · [xxhash.h:5089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5089) · [LMX description: text_hash_extra_xxhash_modern.lmx:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-211)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5089 (xxhash_modern: XXH3_scrambleAcc_avx512)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5089) · [LMX description: text_hash_extra_xxhash_modern.lmx:211](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-211)


<a id="method-capi_e30849b89f0144a5"></a>
## `XXH3_scrambleAcc_lasx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void`.

**Call form `XXH3_scrambleAcc_lasx`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Implementation in header:** [xxhash.h:5856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5856) · [LMX description: text_hash_extra_xxhash_modern.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-212)

Source: [xxhash.h:5856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5856) · [LMX description: text_hash_extra_xxhash_modern.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-212)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5856 (xxhash_modern: XXH3_scrambleAcc_lasx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5856) · [LMX description: text_hash_extra_xxhash_modern.lmx:212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-212)


<a id="method-capi_1680c2be9980631b"></a>
## `XXH3_scrambleAcc_lsx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void`.

**Call form `XXH3_scrambleAcc_lsx`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Implementation in header:** [xxhash.h:5792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5792) · [LMX description: text_hash_extra_xxhash_modern.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-213)

Source: [xxhash.h:5792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5792) · [LMX description: text_hash_extra_xxhash_modern.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-213)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5792 (xxhash_modern: XXH3_scrambleAcc_lsx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5792) · [LMX description: text_hash_extra_xxhash_modern.lmx:213](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-213)


<a id="method-capi_b880b90303149929"></a>
## `XXH3_scrambleAcc_neon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void XXH3_scrambleAcc_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void`.

**Call form `XXH3_scrambleAcc_neon`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Implementation in header:** [xxhash.h:5519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5519) · [LMX description: text_hash_extra_xxhash_modern.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-214)

Source: [xxhash.h:5519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5519) · [LMX description: text_hash_extra_xxhash_modern.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-214)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5519 (xxhash_modern: XXH3_scrambleAcc_neon)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5519) · [LMX description: text_hash_extra_xxhash_modern.lmx:214](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-214)


<a id="method-capi_97f4f147cc069c63"></a>
## `XXH3_scrambleAcc_rvv`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void XXH3_scrambleAcc_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void`.

**Call form `XXH3_scrambleAcc_rvv`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Implementation in header:** [xxhash.h:5939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5939) · [LMX description: text_hash_extra_xxhash_modern.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-215)

Source: [xxhash.h:5939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5939) · [LMX description: text_hash_extra_xxhash_modern.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-215)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5939 (xxhash_modern: XXH3_scrambleAcc_rvv)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5939) · [LMX description: text_hash_extra_xxhash_modern.lmx:215](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-215)


<a id="method-capi_31f0167e709bb7ef"></a>
## `XXH3_scrambleAcc_scalar`

Scrambles the accumulators after a large chunk has been read

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_scrambleAcc_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_scrambleAcc_scalar`](../hash.lm2#L2255):**

```lm2
hash\xxhash_modern\XXH3_scrambleAcc_scalar(input_acc input_secret)
```

**Implementation in header:** [xxhash.h:6122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6122) · [LMX adapter: hash.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2246)

Source: [xxhash.h:6117](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6117) · [LMX adapter: hash.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2246) · [xxhash.h:6122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6122) · [LMX adapter: hash.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2246)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6122 (xxhash_modern: XXH3_scrambleAcc_scalar)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6122) · [LMX adapter: hash.lm2:2246](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2246)


<a id="method-capi_d523b2b61a48315e"></a>
## `XXH3_scrambleAcc_sse2`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_scrambleAcc_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Call form `XXH3_scrambleAcc_sse2`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Implementation in header:** [xxhash.h:5284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5284) · [LMX description: text_hash_extra_xxhash_modern.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-217)

Source: [xxhash.h:5284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5284) · [LMX description: text_hash_extra_xxhash_modern.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-217)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5284 (xxhash_modern: XXH3_scrambleAcc_sse2)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5284) · [LMX description: text_hash_extra_xxhash_modern.lmx:217](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-217)


<a id="method-capi_6cebb4ceafdbe727"></a>
## `XXH3_scrambleAcc_vsx`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void`.

**Call form `XXH3_scrambleAcc_vsx`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Implementation in header:** [xxhash.h:5614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5614) · [LMX description: text_hash_extra_xxhash_modern.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-218)

Source: [xxhash.h:5614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5614) · [LMX description: text_hash_extra_xxhash_modern.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-218)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:5614 (xxhash_modern: XXH3_scrambleAcc_vsx)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5614) · [LMX description: text_hash_extra_xxhash_modern.lmx:218](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Ftext_hash_extra_xxhash_modern.lmx&lang=en#line-218)


<a id="method-capi_7e40c7143c800e01"></a>
## `XXH3_update`

This function accepts f_acc and f_scramble as function pointers, making it possible to implement multiple variants with different acc & scramble stages. This is notably useful to implement multiple vector variants with different intrinsics.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `XXH3_state_t_ptr_XXH_RESTRICT_const` | Streaming XXH3 state containing accumulators, buffered input, total byte count and secret selection. † |
| `input` | `const_xxh_u8_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `f_acc` | `XXH3_f_accumulate` | Selected scalar or vectorized implementation for accumulating input stripes. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Selected implementation for scrambling the accumulator lanes between blocks. † |

**LMX result type:** `XXH_errorcode`.

```c
XXH_FORCE_INLINE XXH_errorcode XXH3_update ( XXH3_state_t * XXH_RESTRICT const state , const xxh_u8 * XXH_RESTRICT input , size_t len , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE XXH_errorcode`.

**Call shape [`XXH3_update`](../hash.lm2#L1200):**

```lm2
hash\xxhash_modern\XXH3_update(input_state input_input input_len input_f_acc input_f_scramble)
```

**Implementation in header:** [xxhash.h:6742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6742) · [LMX adapter: hash.lm2:1183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1183)

Source: [xxhash.h:6737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6737) · [LMX adapter: hash.lm2:1183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1183) · [xxhash.h:6742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6742) · [LMX adapter: hash.lm2:1183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1183)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6742 (xxhash_modern: XXH3_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6742) · [LMX adapter: hash.lm2:1183](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1183)


<a id="method-capi_91f925b5ad5e4c93"></a>
## `XXH3_update_regular`

Both XXH3_64bits_update and XXH3_128bits_update use this routine.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `state` | `@XXH_NOESCAPE_XXH3_state_t` | Streaming XXH3 state containing accumulators, buffered input, total byte count and secret selection. † |
| `input` | `@XXH_NOESCAPE_const_void` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |

**LMX result type:** `XXH_errorcode`.

```c
XXH_NO_INLINE XXH_errorcode XXH3_update_regular ( XXH_NOESCAPE XXH3_state_t * state , XXH_NOESCAPE const void * input , size_t len )
```

**Native result:** `XXH_NO_INLINE XXH_errorcode`.

**Call shape [`XXH3_update_regular`](../hash.lm2#L1762):**

```lm2
hash\xxhash_modern\XXH3_update_regular(input_state input_input input_len)
```

**Implementation in header:** [xxhash.h:6825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6825) · [LMX adapter: hash.lm2:1751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1751)

Source: [xxhash.h:6821](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6821) · [LMX adapter: hash.lm2:1751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1751) · [xxhash.h:6825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6825) · [LMX adapter: hash.lm2:1751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1751)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6825 (xxhash_modern: XXH3_update_regular)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6825) · [LMX adapter: hash.lm2:1751](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1751)


<a id="method-capi_9414e22b0fb42608"></a>
## `XXH64`

Calculates the 64-bit hash of `input` using xxHash64.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash's output predictably. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64 ( XXH_NOESCAPE const void * input , size_t length , XXH64_hash_t seed )
```

**Result:** The calculated 64-bit xxHash64 value.

**Call shape [`XXH64`](../hash.lm2#L1922):**

```lm2
hash\xxhash_modern\XXH64(input_input input_length input_seed)
```

<details>
<summary>Details from the library documentation</summary>

pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

see: `single_shot_example` "Single Shot Example" for an example.

</details>

**Implementation in header:** [xxhash.h:3705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3705) · [LMX adapter: hash.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1902)

Source: [xxhash.h:893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-893) · [LMX adapter: hash.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1902) · [xxhash.h:909](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-909) · [LMX adapter: hash.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1902)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:909 (xxhash_modern: XXH64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-909) · [LMX adapter: hash.lm2:1902](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1902)


<a id="method-capi_500862020779b3c2"></a>
## `XXH64_canonicalFromHash`

Converts an `XXH64_hash_t` to a big endian `XXH64_canonical_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@XXH_NOESCAPE_XXH64_canonical_t` | The `XXH64_canonical_t` pointer to be stored to. |
| `hash` | `XXH64_hash_t` | The `XXH64_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH_NOESCAPE XXH64_canonical_t * dst , XXH64_hash_t hash )
```

**Native result:** `void`.

**Call shape [`XXH64_canonicalFromHash`](../hash.lm2#L1802):**

```lm2
hash\xxhash_modern\XXH64_canonicalFromHash(input_dst input_hash)
```

<details>
<summary>Details from the library documentation</summary>

dst must not be `NULL`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

</details>

**Implementation in header:** [xxhash.h:3819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3819) · [LMX adapter: hash.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1795)

Source: [xxhash.h:1022](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1022) · [LMX adapter: hash.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1795) · [xxhash.h:1033](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1033) · [LMX adapter: hash.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1795)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1033 (xxhash_modern: XXH64_canonicalFromHash)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1033) · [LMX adapter: hash.lm2:1795](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1795)


<a id="method-capi_6eb37a2d22285302"></a>
## `XXH64_consumeLong`

Consumes a block of data for XXH64().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | In/out accumulator lanes updated while consuming long input blocks. † |
| `input` | `xxh_u8_const_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `const: @xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH64_consumeLong ( xxh_u64 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

**Result:** the end input pointer.

**Call shape [`XXH64_consumeLong`](../hash.lm2#L2567):**

```lm2
hash\xxhash_modern\XXH64_consumeLong(input_acc input_input input_len input_align)
```

**Implementation in header:** [xxhash.h:3564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3564) · [LMX adapter: hash.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2553)

Source: [xxhash.h:3557](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3557) · [LMX adapter: hash.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2553) · [xxhash.h:3564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3564) · [LMX adapter: hash.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2553)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3564 (xxhash_modern: XXH64_consumeLong)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3564) · [LMX adapter: hash.lm2:2553](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2553)


<a id="method-capi_f50f353f7d790d74"></a>
## `XXH64_copyState`

Copies one `XXH64_state_t` to another.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst_state` | `@XXH_NOESCAPE_XXH64_state_t` | The state to copy to. |
| `src_state` | `const: @XXH64_state_t` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH64_copyState ( XXH_NOESCAPE XXH64_state_t * dst_state , const XXH64_state_t * src_state )
```

**Native result:** `void`.

**Call shape [`XXH64_copyState`](../hash.lm2#L1844):**

```lm2
hash\xxhash_modern\XXH64_copyState(input_dst_state input_src_state)
```

<details>
<summary>Details from the library documentation</summary>

dst_state and `src_state` must not be `NULL` and must not overlap.

pre:

</details>

**Implementation in header:** [xxhash.h:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3739) · [LMX adapter: hash.lm2:1837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1837)

Source: [xxhash.h:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-946) · [LMX adapter: hash.lm2:1837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1837) · [xxhash.h:954](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-954) · [LMX adapter: hash.lm2:1837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1837)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:954 (xxhash_modern: XXH64_copyState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-954) · [LMX adapter: hash.lm2:1837](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1837)


<a id="method-capi_ad37dd8a3a733aff"></a>
## `XXH64_createState`

Allocates an `XXH64_state_t`.

### Arguments

No arguments.

**LMX result type:** `@XXH_MALLOCF_XXH64_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH64_state_t * XXH64_createState ( void )
```

**Result:** An allocated pointer of `XXH64_state_t` on success.
`NULL` on failure.

**Call shape [`XXH64_createState`](../hash.lm2#L2624):**

```lm2
hash\xxhash_modern\XXH64_createState()
```

<a id="worked-capi_ad37dd8a3a733aff"></a>
**LMX example · `XXH64_createState`**

Save the address returned by `XXH64_createState` and check it before accessing the data.

```lm2
address :@hash\xxhash_modern\XXH_MALLOCF_XXH64_state_t hash\xxhash_modern\XXH64_createState()
hasAddress :int (address != 0)
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

<details>
<summary>Details from the library documentation</summary>

note: Must be freed with XXH64_freeState().

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3727) · [LMX adapter: hash.lm2:2617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2617)

Source: [xxhash.h:921](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-921) · [LMX adapter: hash.lm2:2617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2617) · [xxhash.h:931](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-931) · [LMX adapter: hash.lm2:2617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2617)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:931 (xxhash_modern: XXH64_createState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-931) · [LMX adapter: hash.lm2:2617](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2617)


<a id="method-capi_0dc543cb77af2d6b"></a>
## `XXH64_digest`

Returns the calculated hash value from an `XXH64_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH64_state_t` | The state struct to calculate the hash from. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_digest ( XXH_NOESCAPE const XXH64_state_t * statePtr )
```

**Result:** The calculated 64-bit xxHash64 value from that state.

**Call shape [`XXH64_digest`](../hash.lm2#L2736):**

```lm2
hash\xxhash_modern\XXH64_digest(input_statePtr)
```

<a id="worked-capi_0dc543cb77af2d6b"></a>
**LMX example · `XXH64_digest`**

Collect the inputs of `XXH64_digest` in one method description.

```lm2
ReadXXH64Digest:
    statePtr :@hash\xxhash_modern\XXH_NOESCAPE_const_XXH64_state_t
    return: hash\xxhash_modern\XXH_PUREF_XXH64_hash_t
    run:
        return: hash\xxhash_modern\XXH64_digest(statePtr)
```

Calling `run` yields a `XXH_PUREF_XXH64_hash_t` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note:
Calling XXH64_digest() will not affect `statePtr`, so you can update,
digest, and update again.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3800) · [LMX adapter: hash.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2729)

Source: [xxhash.h:997](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-997) · [LMX adapter: hash.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2729) · [xxhash.h:1013](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1013) · [LMX adapter: hash.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2729)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1013 (xxhash_modern: XXH64_digest)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1013) · [LMX adapter: hash.lm2:2729](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2729)

<a id="scenario-xxhash-stream-snapshot"></a>
**Read an intermediate hash and continue the stream**

Feed “first-” into XXH64, read an intermediate digest, then append “second”. Create the state once and use seed 42.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/hash.lm2"

XxhashStreamSnapshot:
    return: int
    run:
        []char:
            first := "first-"
            second := "second"
            whole := "first-second"
        state :@hash\xxhash_modern\XXH64_state_t hash\XXH64_createState()
        if: state = 0
            return: 1
        failed :int (hash\XXH64_reset(state 42) != 0)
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

The intermediate digest matches the prefix; the final digest matches the entire message. Reading a digest does not reset accumulated state.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fxxhash-stream-snapshot.lm3&lang=en&ref=main#line-1)


<a id="method-capi_d215c06bd00a4190"></a>
## `XXH64_endian_align`

The implementation for `XXH64`().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const: @xxh_u8` | , len , seed Directly passed from `XXH64`(). |
| `len` | `size_t` | Directly passed from `XXH64`(). (argument 2 of the source group `input, len, seed`). |
| `seed` | `xxh_u64` | Directly passed from `XXH64`(). (argument 3 of the source group `input, len, seed`). |
| `align` | `XXH_alignment` | Whether `input` is aligned. |

**LMX result type:** `XXH_PUREF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_endian_align ( const xxh_u8 * input , size_t len , xxh_u64 seed , XXH_alignment align )
```

**Result:** The calculated hash.

**Call shape [`XXH64_endian_align`](../hash.lm2#L2195):**

```lm2
hash\xxhash_modern\XXH64_endian_align(input_input input_len input_seed input_align)
```

**Implementation in header:** [xxhash.h:3682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3682) · [LMX adapter: hash.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2182)

Source: [xxhash.h:3673](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3673) · [LMX adapter: hash.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2182) · [xxhash.h:3682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3682) · [LMX adapter: hash.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2182) · [xxhash.h:3677](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3677) · [LMX adapter: hash.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2182)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3682 (xxhash_modern: XXH64_endian_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3682) · [LMX adapter: hash.lm2:2182](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2182)


<a id="method-capi_6466829dba2afc95"></a>
## `XXH64_finalize`

Processes the last 0-31 bytes of `ptr.`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `xxh_u64` | The hash to finalize. |
| `ptr` | `const: @xxh_u8` | The pointer to the remaining input. |
| `len` | `size_t` | The remaining length, modulo 32. |
| `align` | `XXH_alignment` | Whether `ptr` is aligned. |

**LMX result type:** `XXH_STATIC_XXH_PUREF_xxh_u64`.

```c
XXH_STATIC XXH_PUREF xxh_u64 XXH64_finalize ( xxh_u64 hash , const xxh_u8 * ptr , size_t len , XXH_alignment align )
```

**Result:** The finalized hash

**Call shape [`XXH64_finalize`](../hash.lm2#L2585):**

```lm2
hash\xxhash_modern\XXH64_finalize(input_hash input_ptr input_len input_align)
```

<details>
<summary>Details from the library documentation</summary>

There may be up to 31 bytes remaining to consume from the input.
This final stage will digest them to ensure that all input bytes are present
in the final mix.

see: XXH32_finalize().

</details>

**Implementation in header:** [xxhash.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3638) · [LMX adapter: hash.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2572)

Source: [xxhash.h:3622](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3622) · [LMX adapter: hash.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2572) · [xxhash.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3638) · [LMX adapter: hash.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2572)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3638 (xxhash_modern: XXH64_finalize)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3638) · [LMX adapter: hash.lm2:2572](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2572)


<a id="method-capi_c6cd13b317a9dea6"></a>
## `XXH64_freeState`

Frees an `XXH64_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH64_state_t` | A pointer to an `XXH64_state_t` allocated with `XXH64_createState`(). |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )
```

**Result:** `XXH_OK`.

**Call shape [`XXH64_freeState`](../hash.lm2#L2658):**

```lm2
hash\xxhash_modern\XXH64_freeState(input_statePtr)
```

<details>
<summary>Details from the library documentation</summary>

note: `statePtr` must be allocated with XXH64_createState().

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3732) · [LMX adapter: hash.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2651)

Source: [xxhash.h:933](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-933) · [LMX adapter: hash.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2651) · [xxhash.h:944](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-944) · [LMX adapter: hash.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2651)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:944 (xxhash_modern: XXH64_freeState)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-944) · [LMX adapter: hash.lm2:2651](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2651)


<a id="method-capi_bb994af40cae9290"></a>
## `XXH64_hashFromCanonical`

Converts an `XXH64_canonical_t` to a native `XXH64_hash_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@XXH_NOESCAPE_const_XXH64_canonical_t` | The `XXH64_canonical_t` to convert. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_hashFromCanonical ( XXH_NOESCAPE const XXH64_canonical_t * src )
```

**Result:** The converted hash.

**Call shape [`XXH64_hashFromCanonical`](../hash.lm2#L2724):**

```lm2
hash\xxhash_modern\XXH64_hashFromCanonical(input_src)
```

<details>
<summary>Details from the library documentation</summary>

src must not be `NULL`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

</details>

**Implementation in header:** [xxhash.h:3827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3827) · [LMX adapter: hash.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2717)

Source: [xxhash.h:1035](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1035) · [LMX adapter: hash.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2717) · [xxhash.h:1047](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1047) · [LMX adapter: hash.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2717)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:1047 (xxhash_modern: XXH64_hashFromCanonical)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-1047) · [LMX adapter: hash.lm2:2717](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2717)


<a id="method-capi_7ed2d2c8ea97a947"></a>
## `XXH64_initAccs`

Sets up the initial accumulator state for XXH64().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `@xxh_u64` | Destination array for the initialized hash-accumulator lanes. † |
| `seed` | `xxh_u64` | Seed mixed into the hash calculation. † |

```c
XXH_FORCE_INLINE void XXH64_initAccs ( xxh_u64 * acc , xxh_u64 seed )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH64_initAccs`](../hash.lm2#L2219):**

```lm2
hash\xxhash_modern\XXH64_initAccs(input_acc input_seed)
```

**Implementation in header:** [xxhash.h:3548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3548) · [LMX adapter: hash.lm2:2212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2212)

Source: [xxhash.h:3543](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3543) · [LMX adapter: hash.lm2:2212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2212) · [xxhash.h:3548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3548) · [LMX adapter: hash.lm2:2212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2212)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3548 (xxhash_modern: XXH64_initAccs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3548) · [LMX adapter: hash.lm2:2212](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2212)


<a id="method-capi_b2d79ba51ae27877"></a>
## `XXH64_mergeAccs`

Merges the accumulator lanes together for XXH64()

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `const: @xxh_u64` | Input accumulator lanes folded into the final combined hash state. † |

**LMX result type:** `XXH_PUREF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_mergeAccs ( const xxh_u64 * acc )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u64`.

**Call shape [`XXH64_mergeAccs`](../hash.lm2#L2795):**

```lm2
hash\xxhash_modern\XXH64_mergeAccs(input_acc)
```

**Implementation in header:** [xxhash.h:3600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3600) · [LMX adapter: hash.lm2:2789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2789)

Source: [xxhash.h:3595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3595) · [LMX adapter: hash.lm2:2789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2789) · [xxhash.h:3600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3600) · [LMX adapter: hash.lm2:2789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2789)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3600 (xxhash_modern: XXH64_mergeAccs)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3600) · [LMX adapter: hash.lm2:2789](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2789)


<a id="method-capi_e70bc7022925e138"></a>
## `XXH64_reset`

Resets an `XXH64_state_t` to begin a new hash.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH64_state_t` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_reset ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH64_hash_t seed )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH64_reset`](../hash.lm2#L1816):**

```lm2
hash\xxhash_modern\XXH64_reset(input_statePtr input_seed)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
note: This function resets and seeds a state. Call it before `XXH64_update`().

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3745) · [LMX adapter: hash.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1807)

Source: [xxhash.h:956](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-956) · [LMX adapter: hash.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1807) · [xxhash.h:972](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-972) · [LMX adapter: hash.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1807)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:972 (xxhash_modern: XXH64_reset)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-972) · [LMX adapter: hash.lm2:1807](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1807)


<a id="method-capi_33d0039e2448633a"></a>
## `XXH64_update`

Consumes a block of `input` to an `XXH64_state_t`.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH64_state_t` | The state struct to update. |
| `input` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_update ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH_NOESCAPE const void * input , size_t length )
```

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

**Call shape [`XXH64_update`](../hash.lm2#L1832):**

```lm2
hash\xxhash_modern\XXH64_update(input_statePtr input_input input_length)
```

<details>
<summary>Details from the library documentation</summary>

statePtr must not be `NULL`.

pre:
pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

note: Call this to incrementally consume blocks of data.

see: `streaming_example` "Streaming Example"

</details>

**Implementation in header:** [xxhash.h:3755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3755) · [LMX adapter: hash.lm2:1821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1821)

Source: [xxhash.h:974](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-974) · [LMX adapter: hash.lm2:1821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1821) · [xxhash.h:995](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-995) · [LMX adapter: hash.lm2:1821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1821)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:995 (xxhash_modern: XXH64_update)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-995) · [LMX adapter: hash.lm2:1821](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1821)


<a id="method-capi_fc3a42549028395c"></a>
## `XXH_mult32to64`

Calculates a 32-bit to 64-bit long multiply.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `xxh_u64` | , y Numbers to be multiplied |
| `y` | `xxh_u64` | Numbers to be multiplied (argument 2 of the source group `x, y`). |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_mult32to64 ( xxh_u64 x , xxh_u64 y )
```

**Result:** 64-bit product of the low 32 bits of `x` and `y.`

**Call shape [`XXH_mult32to64`](../hash.lm2#L2839):**

```lm2
hash\xxhash_modern\XXH_mult32to64(input_x input_y)
```

<a id="worked-capi_fc3a42549028395c"></a>
**LMX example · `XXH_mult32to64`**

Collect the inputs of `XXH_mult32to64` in one method description.

```lm2
ReadXXHMult32to64:
    x :hash\xxhash_modern\xxh_u64
    y :hash\xxhash_modern\xxh_u64
    return: hash\xxhash_modern\xxh_u64
    run:
        return: hash\xxhash_modern\XXH_mult32to64(x y)
```

Calling `run` yields a `xxh_u64` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

Implemented as a macro.

Wraps `__emulu` on MSVC x86 because it tends to call `__allmul` when it doesn't
need to (but it shouldn't need to anyways, it is about 7 instructions to do
a 64x64 multiply...). Since we know that this will _always_ emit `MULL`, we
use that instead of the normal method.

If you are compiling for platforms like Thumb-1 and don't have a better option,
you may also want to write your own long multiply routine here.

</details>

**Implementation in header:** [xxhash.h:4450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4450) · [LMX adapter: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2831)

Source: [xxhash.h:4433](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4433) · [LMX adapter: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2831) · [xxhash.h:4450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4450) · [LMX adapter: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2831) · [xxhash.h:4446](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4446) · [LMX adapter: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2831)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4450 (xxhash_modern: XXH_mult32to64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4450) · [LMX adapter: hash.lm2:2831](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2831)


<a id="method-capi_afa73e02fa14ab14"></a>
## `XXH_mult32to64_add64`

In XXH3_scalarRound(), GCC and Clang have a similar codegen issue, where they emit an excess mask and a full 64-bit multiply-add (MADD X-form).

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `lhs` | `xxh_u64` | Integer operand whose low 32 bits participate in the product. † |
| `rhs` | `xxh_u64` | Integer operand whose low 32 bits participate in the product. † |
| `acc` | `xxh_u64` | 64-bit addend combined with the 32-by-32-bit product. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_mult32to64_add64 ( xxh_u64 lhs , xxh_u64 rhs , xxh_u64 acc )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH_mult32to64_add64`](../hash.lm2#L2827):**

```lm2
hash\xxhash_modern\XXH_mult32to64_add64(input_lhs input_rhs input_acc)
```

<details>
<summary>Details from the library documentation</summary>

While this might not seem like much, as AArch64 is a 64-bit architecture, only
big Cortex designs have a full 64-bit multiplier.

On the little cores, the smaller 32-bit multiplier is used, and full 64-bit
multiplies expand to 2-3 multiplies in microcode. This has a major penalty
of up to 4 latency cycles and 2 stall cycles in the multiply pipeline.

Thankfully, AArch64 still provides the 32-bit long multiply-add (UMADDL) which does
not have this penalty and does the mask automatically.

</details>

**Implementation in header — source variants:** [xxhash.h:6027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6027) · [LMX adapter: hash.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2818) · [xxhash.h:6036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6036) · [LMX adapter: hash.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2818)

Source: [xxhash.h:6012](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6012) · [LMX adapter: hash.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2818) · [xxhash.h:6027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6027) · [LMX adapter: hash.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2818)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:6027 (xxhash_modern: XXH_mult32to64_add64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6027) · [LMX adapter: hash.lm2:2818](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2818)


<a id="method-capi_07fa92b2f3cf2af4"></a>
## `XXH_readBE32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memPtr` | `const: @` | Input address of the fixed-width integer bytes to load in the specified byte order. † |

**LMX result type:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readBE32 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape [`XXH_readBE32`](../hash.lm2#L1120):**

```lm2
hash\xxhash_modern\XXH_readBE32(input_memPtr)
```

**Implementation in header — source variants:** [xxhash.h:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2871) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115) · [xxhash.h:2886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2886) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115)

Source: [xxhash.h:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2871) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2871 (xxhash_modern: XXH_readBE32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2871) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115)


<a id="method-capi_2f5aee7c7a1cd1de"></a>
## `XXH_readBE64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memPtr` | `const: @` | Input address of the fixed-width integer bytes to load in the specified byte order. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readBE64 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH_readBE64`](../hash.lm2#L1135):**

```lm2
hash\xxhash_modern\XXH_readBE64(input_memPtr)
```

**Implementation in header — source variants:** [xxhash.h:3436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3436) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130) · [xxhash.h:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3455) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130)

Source: [xxhash.h:3436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3436) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3436 (xxhash_modern: XXH_readBE64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3436) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130)


<a id="method-capi_5e1ac1ea1e2590ef"></a>
## `XXH_readLE32`

XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memPtr` | `const: @` | Input address of the fixed-width integer bytes to load in the specified byte order. † |

**LMX result type:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape [`XXH_readLE32`](../hash.lm2#L1126):**

```lm2
hash\xxhash_modern\XXH_readLE32(input_memPtr)
```

<details>
<summary>Details from the library documentation</summary>

This is ideal for older compilers which don't inline memcpy.

</details>

**Implementation in header — source variants:** [xxhash.h:2862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2862) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115) · [xxhash.h:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2881) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115)

Source: [xxhash.h:2855](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2855) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115) · [xxhash.h:2862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2862) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2862 (xxhash_modern: XXH_readLE32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2862) · [LMX adapter: hash.lm2:1115](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1115)


<a id="method-capi_804afe076de25b07"></a>
## `XXH_readLE32_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const: @` | Input address of the fixed-width integer bytes to load in the specified byte order. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32_align ( const void * ptr , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape [`XXH_readLE32_align`](../hash.lm2#L1399):**

```lm2
hash\xxhash_modern\XXH_readLE32_align(input_ptr input_align)
```

**Implementation in header:** [xxhash.h:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2893) · [LMX adapter: hash.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1391)

Source: [xxhash.h:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2893) · [LMX adapter: hash.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1391)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:2893 (xxhash_modern: XXH_readLE32_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2893) · [LMX adapter: hash.lm2:1391](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1391)


<a id="method-capi_fe72815877933aa8"></a>
## `XXH_readLE64`

XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memPtr` | `const: @` | Input address of the fixed-width integer bytes to load in the specified byte order. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH_readLE64`](../hash.lm2#L1141):**

```lm2
hash\xxhash_modern\XXH_readLE64(input_memPtr)
```

**Implementation in header — source variants:** [xxhash.h:3423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3423) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130) · [xxhash.h:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3450) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130)

Source: [xxhash.h:3420](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3420) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130) · [xxhash.h:3423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3423) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3423 (xxhash_modern: XXH_readLE64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3423) · [LMX adapter: hash.lm2:1130](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1130)


<a id="method-capi_2f93d7b29162ead5"></a>
## `XXH_readLE64_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const: @` | Input address of the fixed-width integer bytes to load in the specified byte order. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64_align ( const void * ptr , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH_readLE64_align`](../hash.lm2#L1411):**

```lm2
hash\xxhash_modern\XXH_readLE64_align(input_ptr input_align)
```

**Implementation in header:** [xxhash.h:3462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3462) · [LMX adapter: hash.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1403)

Source: [xxhash.h:3462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3462) · [LMX adapter: hash.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1403)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:3462 (xxhash_modern: XXH_readLE64_align)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3462) · [LMX adapter: hash.lm2:1403](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1403)


<a id="method-capi_15cbd2784a41bcd1"></a>
## `XXH_vec_loadu`

Performs an unaligned vector load and byte swaps it on big endian.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const: @` | Input memory address from which the vector elements are loaded. † |

**LMX result type:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_loadu ( const void * ptr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape [`XXH_vec_loadu`](../hash.lm2#L1161):**

```lm2
hash\xxhash_modern\XXH_vec_loadu(input_ptr)
```

**Implementation in header:** [xxhash.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4321) · [LMX adapter: hash.lm2:1155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1155)

Source: [xxhash.h:4318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4318) · [LMX adapter: hash.lm2:1155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1155) · [xxhash.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4321) · [LMX adapter: hash.lm2:1155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1155)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4321 (xxhash_modern: XXH_vec_loadu)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4321) · [LMX adapter: hash.lm2:1155](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1155)


<a id="method-capi_cc39d506f9a17030"></a>
## `XXH_vec_mule`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `xxh_u32x4` | Input vector supplying the even or odd 32-bit lanes selected by this multiplication. † |
| `b` | `xxh_u32x4` | Input vector supplying the even or odd 32-bit lanes selected by this multiplication. † |

**LMX result type:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mule ( xxh_u32x4 a , xxh_u32x4 b )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape [`XXH_vec_mule`](../hash.lm2#L2806):**

```lm2
hash\xxhash_modern\XXH_vec_mule(input_a input_b)
```

**Implementation in header:** [xxhash.h:4355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4355) · [LMX adapter: hash.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2800)

Source: [xxhash.h:4355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4355) · [LMX adapter: hash.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2800)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4355 (xxhash_modern: XXH_vec_mule)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4355) · [LMX adapter: hash.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2800)


<a id="method-capi_dd9e7909556c6d06"></a>
## `XXH_vec_mulo`

Adapted from https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `xxh_u32x4` | Input vector supplying the even or odd 32-bit lanes selected by this multiplication. † |
| `b` | `xxh_u32x4` | Input vector supplying the even or odd 32-bit lanes selected by this multiplication. † |

**LMX result type:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mulo ( xxh_u32x4 a , xxh_u32x4 b )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape [`XXH_vec_mulo`](../hash.lm2#L2813):**

```lm2
hash\xxhash_modern\XXH_vec_mulo(input_a input_b)
```

**Implementation in header:** [xxhash.h:4349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4349) · [LMX adapter: hash.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2800)

Source: [xxhash.h:4348](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4348) · [LMX adapter: hash.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2800) · [xxhash.h:4349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4349) · [LMX adapter: hash.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2800)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4349 (xxhash_modern: XXH_vec_mulo)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4349) · [LMX adapter: hash.lm2:2800](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2800)


<a id="method-capi_707a0b2461c70f17"></a>
## `XXH_vec_revb`

A polyfill for POWER9's vec_revb().

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `xxh_u64x2` | Vector whose element byte order is reversed. † |

**LMX result type:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_revb ( xxh_u64x2 val )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape [`XXH_vec_revb`](../hash.lm2#L2850):**

```lm2
hash\xxhash_modern\XXH_vec_revb(input_val)
```

**Implementation in header:** [xxhash.h:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4309) · [LMX adapter: hash.lm2:2844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2844)

Source: [xxhash.h:4306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4306) · [LMX adapter: hash.lm2:2844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2844) · [xxhash.h:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4309) · [LMX adapter: hash.lm2:2844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2844)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4309 (xxhash_modern: XXH_vec_revb)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4309) · [LMX adapter: hash.lm2:2844](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2844)


<a id="method-capi_040781edb2982009"></a>
## `XXH_versionNumber`

Obtains the xxHash version.

### Arguments

No arguments.

**LMX result type:** `XXH_CONSTF_unsigned`.

```c
XXH_PUBLIC_API XXH_CONSTF unsigned XXH_versionNumber ( void )
```

**Result:** `XXH_VERSION_NUMBER` of the invoked library.

**Call shape [`XXH_versionNumber`](../hash.lm2#L2596):**

```lm2
hash\xxhash_modern\XXH_versionNumber()
```

<a id="worked-capi_040781edb2982009"></a>
**LMX example · `XXH_versionNumber`**

Collect the inputs of `XXH_versionNumber` in one method description.

```lm2
ReadXXHVersionNumber:
    return: hash\xxhash_modern\XXH_CONSTF_unsigned
    run:
        return: hash\xxhash_modern\XXH_versionNumber()
```

Calling `run` yields a `XXH_CONSTF_unsigned` value that another method of the same input type can receive.

<details>
<summary>Details from the library documentation</summary>

This is mostly useful when xxHash is compiled as a shared library,
since the returned value comes from the library, as opposed to header file.

</details>

**Implementation in header:** [xxhash.h:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2907) · [LMX adapter: hash.lm2:2589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2589)

Source: [xxhash.h:555](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-555) · [LMX adapter: hash.lm2:2589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2589) · [xxhash.h:563](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-563) · [LMX adapter: hash.lm2:2589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2589)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:563 (xxhash_modern: XXH_versionNumber)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-563) · [LMX adapter: hash.lm2:2589](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2589)


<a id="method-capi_6dd2b3652beba0d0"></a>
## `XXH_vld1q_u64`

`vld1q_u64` but faster and alignment-safe.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const: @` | Input memory address from which the vector elements are loaded. † |

**LMX result type:** `uint64x2_t`.

```c
XXH_FORCE_INLINE uint64x2_t XXH_vld1q_u64 ( void const * ptr )
```

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Call shape [`XXH_vld1q_u64`](../hash.lm2#L1151):**

```lm2
hash\xxhash_modern\XXH_vld1q_u64(input_ptr)
```

<details>
<summary>Details from the library documentation</summary>

On AArch64, unaligned access is always safe, but on ARMv7-a, it is only
*conditionally* safe (`vld1` has an alignment bit like `movdq[ua]` in x86).

GCC for AArch64 sees `vld1q_u8` as an intrinsic instead of a load, so it
prohibits load-store optimizations. Therefore, a direct dereference is used.

Otherwise, `vld1q_u8` is used with `vreinterpretq_u8_u64` to do a safe
unaligned load.

</details>

**Implementation in header — source variants:** [xxhash.h:4148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4148) · [LMX adapter: hash.lm2:1145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1145) · [xxhash.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4153) · [LMX adapter: hash.lm2:1145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1145)

Source: [xxhash.h:4134](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4134) · [LMX adapter: hash.lm2:1145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1145) · [xxhash.h:4148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4148) · [LMX adapter: hash.lm2:1145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1145)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4148 (xxhash_modern: XXH_vld1q_u64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4148) · [LMX adapter: hash.lm2:1145](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-1145)


<a id="method-capi_0c78c5dff01fe1c6"></a>
## `XXH_vmlal_high_u32`

XXH_vmlal_low_u32 Assume the compiler converts this to vmlal_high_u32 on aarch64

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `uint64x2_t` | 64-bit vector accumulator to which selected 32-bit lane products are added. † |
| `lhs` | `uint32x4_t` | Input vector supplying the high or low lanes used as multiplication factors. † |
| `rhs` | `uint32x4_t` | Input vector supplying the high or low lanes used as multiplication factors. † |

**LMX result type:** `uint64x2_t`.

```c
XXH_FORCE_INLINE uint64x2_t XXH_vmlal_high_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )
```

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Call shape [`XXH_vmlal_high_u32`](../hash.lm2#L2233):**

```lm2
hash\xxhash_modern\XXH_vmlal_high_u32(input_acc input_lhs input_rhs)
```

**Implementation in header — source variants:** [xxhash.h:4176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4176) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224) · [xxhash.h:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4191) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224)

Source: [xxhash.h:4188](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4188) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224) · [xxhash.h:4176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4176) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4176 (xxhash_modern: XXH_vmlal_high_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4176) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224)


<a id="method-capi_d326d9fed76989a1"></a>
## `XXH_vmlal_low_u32`

`vmlal_u32` on low and high halves of a vector.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `uint64x2_t` | 64-bit vector accumulator to which selected 32-bit lane products are added. † |
| `lhs` | `uint32x4_t` | Input vector supplying the high or low lanes used as multiplication factors. † |
| `rhs` | `uint32x4_t` | Input vector supplying the high or low lanes used as multiplication factors. † |

**LMX result type:** `uint64x2_t`.

```c
XXH_FORCE_INLINE uint64x2_t XXH_vmlal_low_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )
```

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Call shape [`XXH_vmlal_low_u32`](../hash.lm2#L2241):**

```lm2
hash\xxhash_modern\XXH_vmlal_low_u32(input_acc input_lhs input_rhs)
```

<details>
<summary>Details from the library documentation</summary>

This is a workaround for AArch64 GCC < 11 which implemented arm_neon.h with
inline assembly and were therefore incapable of merging the `vget_{low, high}_u32`
with `vmlal_u32`.

</details>

**Implementation in header — source variants:** [xxhash.h:4169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4169) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224) · [xxhash.h:4184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4184) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224)

Source: [xxhash.h:4159](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4159) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224) · [xxhash.h:4169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4169) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4169 (xxhash_modern: XXH_vmlal_low_u32)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4169) · [LMX adapter: hash.lm2:2224](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2224)


<a id="method-capi_ae623d17919ef79c"></a>
## `XXH_writeLE64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@` | Destination storage for the operation result. † |
| `v64` | `xxh_u64` | 64-bit value written to memory in little-endian byte order. † |

```c
XXH_FORCE_INLINE void XXH_writeLE64 ( void * dst , xxh_u64 v64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH_writeLE64`](../hash.lm2#L2076):**

```lm2
hash\xxhash_modern\XXH_writeLE64(input_dst input_v64)
```

**Implementation in header:** [xxhash.h:4987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4987) · [LMX adapter: hash.lm2:2070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2070)

Source: [xxhash.h:4987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4987) · [LMX adapter: hash.lm2:2070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2070)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4987 (xxhash_modern: XXH_writeLE64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4987) · [LMX adapter: hash.lm2:2070](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2070)


<a id="method-capi_158afc6641faedb2"></a>
## `XXH_xorshift64`

Seems to produce slightly better code on GCC for some reason.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v64` | `xxh_u64` | Input word combined by XOR with its shifted copy. † |
| `shift` | `int` | Number of bits by which the input word is shifted before XOR. † |

**LMX result type:** `XXH_CONSTF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_CONSTF xxh_u64 XXH_xorshift64 ( xxh_u64 v64 , int shift )
```

**Native result:** `XXH_FORCE_INLINE XXH_CONSTF xxh_u64`.

**Call shape [`XXH_xorshift64`](../hash.lm2#L2481):**

```lm2
hash\xxhash_modern\XXH_xorshift64(input_v64 input_shift)
```

**Implementation in header:** [xxhash.h:4618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4618) · [LMX adapter: hash.lm2:2473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2473)

Source: [xxhash.h:4617](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4617) · [LMX adapter: hash.lm2:2473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2473) · [xxhash.h:4618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4618) · [LMX adapter: hash.lm2:2473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2473)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [C source: xxhash.h:4618 (xxhash_modern: XXH_xorshift64)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4618) · [LMX adapter: hash.lm2:2473](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fhash.lm2&lang=en#line-2473)
