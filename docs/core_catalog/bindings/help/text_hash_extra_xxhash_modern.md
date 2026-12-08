# text_hash_extra:xxhash_modern — method reference

Pinned source version: `0.8.4`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

<a id="method-capi_7da40c924800d3bd"></a>
## `XXH128`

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

Calculates the 128-bit hash of `data` using XXH3.

**Result:** The calculated 128-bit XXH3 value.

pre:
The memory between `data` and `data` + `len` must be valid,
readable, contiguous memory. However, if `len` is `0`, `data` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

see: `single_shot_example` "Single Shot Example" for an example.

**Call shape [`XXH128`](../hash.lm2#L2021):**

```lm2
hash\xxhash_modern\XXH128(input_data input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7328](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7328)

Source: [xxhash.h:1815](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1815) · [xxhash.h:1831](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1831)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH128](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1831)


<a id="method-capi_a977de4c77947022"></a>
## `XXH128_canonicalFromHash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@XXH_NOESCAPE_XXH128_canonical_t` | The `XXH128_canonical_t` pointer to be stored to. |
| `hash` | `XXH128_hash_t` | The `XXH128_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH128_canonicalFromHash ( XXH_NOESCAPE XXH128_canonical_t * dst , XXH128_hash_t hash )
```

Converts an `XXH128_hash_t` to a big endian `XXH128_canonical_t`.

dst must not be `NULL`.

**Native result:** `void`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape [`XXH128_canonicalFromHash`](../hash.lm2#L1793):**

```lm2
hash\xxhash_modern\XXH128_canonicalFromHash(input_dst input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7422](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7422)

Source: [xxhash.h:1601](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1601) · [xxhash.h:1611](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1611)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH128_canonicalFromHash](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1611)


<a id="method-capi_82050e4386a73973"></a>
## `XXH128_cmp`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h128_1` | `@XXH_NOESCAPE_const_void` | Left-hand side value |
| `h128_2` | `@XXH_NOESCAPE_const_void` | Right-hand side value |

**LMX result type:** `XXH_PUREF_int`.

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_cmp ( XXH_NOESCAPE const void * h128_1 , XXH_NOESCAPE const void * h128_2 )
```

Compares two `XXH128_hash_t`

This comparator is compatible with stdlib's `qsort()`/`bsearch()`.

**Result:** >0 if `h128_1`  > `h128_2`
=0 if `h128_1` == `h128_2`
<0 if `h128_1`  < `h128_2`

**Call shape [`XXH128_cmp`](../hash.lm2#L2856):**

```lm2
hash\xxhash_modern\XXH128_cmp(input_h128_1 input_h128_2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7408)

Source: [xxhash.h:1582](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1582) · [xxhash.h:1594](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1594)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH128_cmp](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1594)


<a id="method-capi_f83924b708b24616"></a>
## `XXH128_hashFromCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@XXH_NOESCAPE_const_XXH128_canonical_t` | The `XXH128_canonical_t` to convert. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128_hashFromCanonical ( XXH_NOESCAPE const XXH128_canonical_t * src )
```

Converts an `XXH128_canonical_t` to a native `XXH128_hash_t`.

src must not be `NULL`.

**Result:** The converted hash.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape [`XXH128_hashFromCanonical`](../hash.lm2#L2795):**

```lm2
hash\xxhash_modern\XXH128_hashFromCanonical(input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7435](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7435)

Source: [xxhash.h:1613](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1613) · [xxhash.h:1624](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1624)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH128_hashFromCanonical](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1624)


<a id="method-capi_b00a50d9054b3b6e"></a>
## `XXH128_isEqual`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `h1` | `XXH128_hash_t` | The 128-bit hash value. |
| `h2` | `XXH128_hash_t` | Another 128-bit hash value. |

**LMX result type:** `XXH_PUREF_int`.

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_isEqual ( XXH128_hash_t h1 , XXH128_hash_t h2 )
```

Check equality of two XXH128_hash_t values

**Result:** `1` if `h1` and `h2` are equal.
`0` if they are not.

**Call shape [`XXH128_isEqual`](../hash.lm2#L771):**

```lm2
hash\xxhash_modern\XXH128_isEqual(input_h1 input_h2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7397](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7397)

Source: [xxhash.h:1571](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1571) · [xxhash.h:1580](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1580)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH128_isEqual](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1580)


<a id="method-capi_53d980204113a47b"></a>
## `XXH128_mix32B`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `XXH128_hash_t` | Current two-word 128-bit accumulator combined with the next 32 input bytes. † |
| `input_1` | `@const_xxh_u8` | One of the two 16-byte input regions combined into the accumulator. † |
| `input_2` | `@const_xxh_u8` | One of the two 16-byte input regions combined into the accumulator. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH128_hash_t XXH128_mix32B ( XXH128_hash_t acc , const xxh_u8 * input_1 , const xxh_u8 * input_2 , const xxh_u8 * secret , XXH64_hash_t seed )
```

A bit slower than XXH3_mix16B, but handles multiply by zero better.

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape [`XXH128_mix32B`](../hash.lm2#L1331):**

```lm2
hash\xxhash_modern\XXH128_mix32B(input_acc input_input_1 input_input_2 input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7064)

Source: [xxhash.h:7060](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7060) · [xxhash.h:7064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7064)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH128_mix32B](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7064)


<a id="method-capi_327485432ae5d732"></a>
## `XXH32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |
| `seed` | `XXH32_hash_t` | The 32-bit seed to alter the hash's output predictably. |

**LMX result type:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32 ( const void * input , size_t length , XXH32_hash_t seed )
```

Calculates the 32-bit hash of `input` using xxHash32.

**Result:** The calculated 32-bit xxHash32 value.

pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

see: `single_shot_example` "Single Shot Example" for an example.

**Call shape [`XXH32`](../hash.lm2#L1569):**

```lm2
hash\xxhash_modern\XXH32(input_input input_length input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3207](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3207)

Source: [xxhash.h:628](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L628) · [xxhash.h:644](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L644)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L644)


<a id="method-capi_f930caf481ee0e13"></a>
## `XXH32_canonicalFromHash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@XXH32_canonical_t` | The `XXH32_canonical_t` pointer to be stored to. |
| `hash` | `XXH32_hash_t` | The `XXH32_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )
```

Converts an `XXH32_hash_t` to a big endian `XXH32_canonical_t`.

dst must not be `NULL`.

**Native result:** `void`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape [`XXH32_canonicalFromHash`](../hash.lm2#L1726):**

```lm2
hash\xxhash_modern\XXH32_canonicalFromHash(input_dst input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3324](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3324)

Source: [xxhash.h:759](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L759) · [xxhash.h:770](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L770)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_canonicalFromHash](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L770)


<a id="method-capi_5218d1d4ff9231ce"></a>
## `XXH32_consumeLong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `xxh_u32_ptr_XXH_RESTRICT` | In/out accumulator lanes updated while consuming long input blocks. † |
| `input` | `xxh_u8_const_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `@const_xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH32_consumeLong ( xxh_u32 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

Consumes a block of data for XXH32().

**Result:** the end input pointer.

**Call shape [`XXH32_consumeLong`](../hash.lm2#L2578):**

```lm2
hash\xxhash_modern\XXH32_consumeLong(input_acc input_input input_len input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3037](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3037)

Source: [xxhash.h:3030](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3030) · [xxhash.h:3037](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3037)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_consumeLong](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3037)


<a id="method-capi_f0ff099a1bef78b9"></a>
## `XXH32_copyState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst_state` | `@XXH32_state_t` | The state to copy to. |
| `src_state` | `@const_XXH32_state_t` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )
```

Copies one `XXH32_state_t` to another.

dst_state and `src_state` must not be `NULL` and must not overlap.

**Native result:** `void`.

pre:

**Call shape [`XXH32_copyState`](../hash.lm2#L1768):**

```lm2
hash\xxhash_modern\XXH32_copyState(input_dst_state input_src_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3242)

Source: [xxhash.h:680](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L680) · [xxhash.h:688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L688)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_copyState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L688)


<a id="method-capi_5f5baa759e6ce78c"></a>
## `XXH32_createState`

### Arguments

No arguments.

**LMX result type:** `@XXH_MALLOCF_XXH32_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH32_state_t * XXH32_createState ( void )
```

Allocates an `XXH32_state_t`.

**Result:** An allocated pointer of `XXH32_state_t` on success.
`NULL` on failure.

note: Must be freed with XXH32_freeState().

see: `streaming_example` "Streaming Example"

**Call shape [`XXH32_createState`](../hash.lm2#L2712):**

```lm2
hash\xxhash_modern\XXH32_createState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [xxhash.h:3230](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3230)

Source: [xxhash.h:656](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L656) · [xxhash.h:666](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L666)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_createState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L666)


<a id="method-capi_b75898e006e14d91"></a>
## `XXH32_digest`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@const_XXH32_state_t` | The state struct to calculate the hash from. |

**LMX result type:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_digest ( const XXH32_state_t * statePtr )
```

Returns the calculated hash value from an `XXH32_state_t`.

statePtr must not be `NULL`.

**Result:** The calculated 32-bit xxHash32 value from that state.

pre:
note:
Calling XXH32_digest() will not affect `statePtr`, so you can update,
digest, and update again.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH32_digest`](../hash.lm2#L2880):**

```lm2
hash\xxhash_modern\XXH32_digest(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3305)

Source: [xxhash.h:731](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L731) · [xxhash.h:747](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L747)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_digest](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L747)


<a id="method-capi_4857118e968f6b43"></a>
## `XXH32_endian_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed` | `xxh_u32` | Seed mixed into the hash calculation. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `XXH_PUREF_xxh_u32`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_endian_align ( const xxh_u8 * input , size_t len , xxh_u32 seed , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Call shape [`XXH32_endian_align`](../hash.lm2#L2308):**

```lm2
hash\xxhash_modern\XXH32_endian_align(input_input input_len input_seed input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3181)

Source: [xxhash.h:3181](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3181)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_endian_align](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3181)


<a id="method-capi_07a17da11114e842"></a>
## `XXH32_freeState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | A pointer to an `XXH32_state_t` allocated with `XXH32_createState`(). |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )
```

Frees an `XXH32_state_t`.

**Result:** `XXH_OK`.

note: `statePtr` must be allocated with XXH32_createState().

see: `streaming_example` "Streaming Example"

**Call shape [`XXH32_freeState`](../hash.lm2#L2742):**

```lm2
hash\xxhash_modern\XXH32_freeState(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3235)

Source: [xxhash.h:667](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L667) · [xxhash.h:679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L679)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_freeState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L679)


<a id="method-capi_1a816a8a97e669ae"></a>
## `XXH32_hashFromCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@const_XXH32_canonical_t` | The `XXH32_canonical_t` to convert. |

**LMX result type:** `XXH_PUREF_XXH32_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )
```

Converts an `XXH32_canonical_t` to a native `XXH32_hash_t`.

src must not be `NULL`.

**Result:** The converted hash.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape [`XXH32_hashFromCanonical`](../hash.lm2#L2868):**

```lm2
hash\xxhash_modern\XXH32_hashFromCanonical(input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3331](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3331)

Source: [xxhash.h:772](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L772) · [xxhash.h:784](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L784)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_hashFromCanonical](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L784)


<a id="method-capi_2ee85297ab4566e6"></a>
## `XXH32_initAccs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `@xxh_u32` | Destination array for the initialized hash-accumulator lanes. † |
| `seed` | `xxh_u32` | Seed mixed into the hash calculation. † |

```c
XXH_FORCE_INLINE void XXH32_initAccs ( xxh_u32 * acc , xxh_u32 seed )
```

Sets up the initial accumulator state for XXH32().

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH32_initAccs`](../hash.lm2#L2338):**

```lm2
hash\xxhash_modern\XXH32_initAccs(input_acc input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3021](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3021)

Source: [xxhash.h:3016](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3016) · [xxhash.h:3021](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3021)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_initAccs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3021)


<a id="method-capi_e6443bdf92ae6edc"></a>
## `XXH32_mergeAccs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `@const_xxh_u32` | Input accumulator lanes folded into the final combined hash state. † |

**LMX result type:** `XXH_PUREF_xxh_u32`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_mergeAccs ( const xxh_u32 * acc )
```

Merges the accumulator lanes together for XXH32()

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Call shape [`XXH32_mergeAccs`](../hash.lm2#L2891):**

```lm2
hash\xxhash_modern\XXH32_mergeAccs(input_acc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3064](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3064)

Source: [xxhash.h:3059](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3059) · [xxhash.h:3064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3064)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_mergeAccs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3064)


<a id="method-capi_7ed9c99e4054dc25"></a>
## `XXH32_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | The state struct to reset. |
| `seed` | `XXH32_hash_t` | The 32-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_reset ( XXH32_state_t * statePtr , XXH32_hash_t seed )
```

Resets an `XXH32_state_t` to begin a new hash.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
note: This function resets and seeds a state. Call it before `XXH32_update`().

see: `streaming_example` "Streaming Example"

**Call shape [`XXH32_reset`](../hash.lm2#L1740):**

```lm2
hash\xxhash_modern\XXH32_reset(input_statePtr input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3248)

Source: [xxhash.h:690](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L690) · [xxhash.h:706](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L706)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_reset](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L706)


<a id="method-capi_afd807ac54ad629a"></a>
## `XXH32_update`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH32_state_t` | The state struct to update. |
| `input` | `const_void_ptr` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH32_update ( XXH32_state_t * statePtr , const void * input , size_t length )
```

Consumes a block of `input` to an `XXH32_state_t`.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

note: Call this to incrementally consume blocks of data.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH32_update`](../hash.lm2#L1756):**

```lm2
hash\xxhash_modern\XXH32_update(input_statePtr input_input input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3259](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3259)

Source: [xxhash.h:708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L708) · [xxhash.h:729](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L729)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH32_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L729)


<a id="method-capi_43c05cb1f434a727"></a>
## `XXH3_128bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `data` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits ( XXH_NOESCAPE const void * data , size_t len )
```

Calculates 128-bit unseeded variant of XXH3 of `data.`

**Result:** The calculated 128-bit variant of XXH3 value.

The 128-bit variant of XXH3 has more strength, but it has a bit of overhead
for shorter inputs.

This is equivalent to `XXH3_128bits_withSeed`() with a seed of `0`, however
it may have slightly better performance due to constant propagation of the
defaults.

see: XXH3_128bits_withSeed(), XXH3_128bits_withSecret(): other seeding variants
see: `single_shot_example` "Single Shot Example" for an example.

**Call shape [`XXH3_128bits`](../hash.lm2#L1992):**

```lm2
hash\xxhash_modern\XXH3_128bits(input_data input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7292)

Source: [xxhash.h:1380](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1380) · [xxhash.h:1398](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1398)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1398)


<a id="method-capi_9cd0c73b7a01d08f"></a>
## `XXH3_128bits_digest`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH3_state_t` | The state struct to calculate the hash from. |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )
```

Returns the calculated XXH3 128-bit hash value from an `XXH3_state_t`.

statePtr must not be `NULL`.

**Result:** The calculated XXH3 128-bit hash value from that state.

pre:
note:
Calling XXH3_128bits_digest() will not affect `statePtr`, so you can update,
digest, and update again.

**Call shape [`XXH3_128bits_digest`](../hash.lm2#L2807):**

```lm2
hash\xxhash_modern\XXH3_128bits_digest(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7377)

Source: [xxhash.h:1549](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1549) · [xxhash.h:1564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1564)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_digest](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1564)


<a id="method-capi_20769341237e24ab"></a>
## `XXH3_128bits_internal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr` | Input data consumed by the operation. † |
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

**Call shape [`XXH3_128bits_internal`](../hash.lm2#L1611):**

```lm2
hash\xxhash_modern\XXH3_128bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hl128)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7268](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7268)

Source: [xxhash.h:7268](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7268)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7268)


<a id="method-capi_c295a4eb7bfa9f71"></a>
## `XXH3_128bits_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )
```

Resets an `XXH3_state_t` to begin a new hash.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
note:
- This function resets `statePtr` and generate a secret with default parameters.
- Call it before `XXH3_128bits_update`().
- Digest will be equivalent to `XXH3_128bits()`.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH3_128bits_reset`](../hash.lm2#L2776):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7343](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7343)

Source: [xxhash.h:1462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1462) · [xxhash.h:1480](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1480)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_reset](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1480)


<a id="method-capi_32669b2540cba4e5"></a>
## `XXH3_128bits_reset_withSecret`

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

Resets an `XXH3_state_t` with secret data to begin a new hash.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

`secret` is referenced, it _must outlive_ the hash streaming session.
Similar to one-shot API, `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`,
and the quality of produced hash values depends on secret's entropy
(secret's content should look like a bunch of random bytes).
When in doubt about the randomness of a candidate `secret`,
consider employing `XXH3_generateSecret()` instead (see below).

pre:
see: `streaming_example` "Streaming Example"

**Call shape [`XXH3_128bits_reset_withSecret`](../hash.lm2#L1871):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecret(input_statePtr input_secret input_secretSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7350](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7350)

Source: [xxhash.h:1502](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1502) · [xxhash.h:1524](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1524)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_reset_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1524)


<a id="method-capi_beda811d0ec6b580"></a>
## `XXH3_128bits_reset_withSecretandSeed`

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

Resets an `XXH3_state_t` with secret data to begin a new hash.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

see: XXH3_64bits_withSecretandSeed(). Contract is identical.

Note: there was a bug in an earlier version of this function (<= v0.8.2)
that would make it generate an incorrect hash value
when `seed` == 0 and `length` < XXH3_MIDSIZE_MAX
and `secret` is different from XXH3_generateSecret_fromSeed().
As stated in the contract, the correct hash result must be
the same as XXH3_128bits_withSeed() when `length` <= XXH3_MIDSIZE_MAX.
Results generated by this older version are wrong, hence not comparable.

**Call shape [`XXH3_128bits_reset_withSecretandSeed`](../hash.lm2#L1912):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7364](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7364)

Source: [xxhash.h:2019](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2019) · [xxhash.h:2041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2041)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_reset_withSecretandSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2041)


<a id="method-capi_c950430659a45a49"></a>
## `XXH3_128bits_reset_withSeed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_128bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )
```

Resets an `XXH3_state_t` with 64-bit seed to begin a new hash.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
note:
- This function resets `statePtr` and generate a secret from `seed`.
- Call it before `XXH3_128bits_update`().
- Digest will be equivalent to `XXH3_128bits_withSeed()`.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH3_128bits_reset_withSeed`](../hash.lm2#L1807):**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSeed(input_statePtr input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7357](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7357)

Source: [xxhash.h:1482](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1482) · [xxhash.h:1501](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1501)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_reset_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1501)


<a id="method-capi_4eda636f720c2859"></a>
## `XXH3_128bits_update`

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

Consumes a block of `input` to an `XXH3_state_t`.

Call this to incrementally consume blocks of data.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
note:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

**Call shape [`XXH3_128bits_update`](../hash.lm2#L1843):**

```lm2
hash\xxhash_modern\XXH3_128bits_update(input_statePtr input_input input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7371](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7371)

Source: [xxhash.h:1526](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1526) · [xxhash.h:1547](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1547)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1547)


<a id="method-capi_4795460fc2bc5511"></a>
## `XXH3_128bits_withSecret`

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

Calculates 128-bit variant of XXH3 with a custom "secret".

**Result:** The calculated 128-bit variant of XXH3 value.

It's possible to provide any blob of bytes as a "secret" to generate the hash.
This makes it more difficult for an external actor to prepare an intentional collision.
The main condition is that `secretSize` *must* be large enough (>= `XXH3_SECRET_SIZE_MIN`).
However, the quality of the secret impacts the dispersion of the hash algorithm.
Therefore, the secret _must_ look like a bunch of random bytes.
Avoid "trivial" or structured data such as repeated sequences or a text document.
Whenever in doubt about the "randomness" of the blob of bytes,
consider employing `XXH3_generateSecret`() instead (see below).
It will generate a proper high entropy secret derived from the blob of bytes.
Another advantage of using XXH3_generateSecret() is that
it guarantees that all bits within the initial blob of bytes
will impact every bit of the output.
This is not necessarily the case when using the blob of bytes directly
because, when hashing _small_ inputs, only a portion of the secret is employed.

see: `single_shot_example` "Single Shot Example" for an example.

**Call shape [`XXH3_128bits_withSecret`](../hash.lm2#L2081):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecret(input_data input_len input_secret input_secretSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7301](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7301)

Source: [xxhash.h:1419](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1419) · [xxhash.h:1446](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1446)


<a id="method-capi_25f409cf9aed049c"></a>
## `XXH3_128bits_withSecretandSeed`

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

Calculates 128-bit seeded variant of XXH3 hash of `data.`

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

see: XXH3_64bits_withSecretandSeed(): contract is the same.

**Call shape [`XXH3_128bits_withSecretandSeed`](../hash.lm2#L2149):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input_input input_length input_secret input_secretSize input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7319](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7319)

Source: [xxhash.h:1981](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1981) · [xxhash.h:1996](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1996)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_withSecretandSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1996)


<a id="method-capi_c6ef21c21ae38a99"></a>
## `XXH3_128bits_withSeed`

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

Calculates 128-bit seeded variant of XXH3 hash of `data.`

**Result:** The calculated 128-bit variant of XXH3 value.

note:
seed == 0 produces the same results as `XXH3_64bits`().

This variant generates a custom secret on the fly based on default secret
altered using the `seed` value.

While this operation is decently fast, note that it's not completely free.

see: XXH3_128bits(), XXH3_128bits_withSecret(): other seeding variants
see: `single_shot_example` "Single Shot Example" for an example.

**Call shape [`XXH3_128bits_withSeed`](../hash.lm2#L2030):**

```lm2
hash\xxhash_modern\XXH3_128bits_withSeed(input_data input_len input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7310](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7310)

Source: [xxhash.h:1399](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1399) · [xxhash.h:1418](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1418)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_128bits_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1418)


<a id="method-capi_ef396c0b182c0973"></a>
## `XXH3_64bits`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@XXH_NOESCAPE_const_void` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits ( XXH_NOESCAPE const void * input , size_t length )
```

Calculates 64-bit unseeded variant of XXH3 hash of `input.`

**Result:** The calculated 64-bit XXH3 hash value.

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

**Call shape [`XXH3_64bits`](../hash.lm2#L2005):**

```lm2
hash\xxhash_modern\XXH3_64bits(input_input input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6469](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6469)

Source: [xxhash.h:1127](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1127) · [xxhash.h:1149](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1149)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1149)


<a id="method-capi_51e31110af40536b"></a>
## `XXH3_64bits_digest`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH3_state_t` | The state struct to calculate the hash from. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_digest ( XXH_NOESCAPE const XXH3_state_t * statePtr )
```

Returns the calculated XXH3 64-bit hash value from an `XXH3_state_t`.

statePtr must not be `NULL`.

**Result:** The calculated XXH3 64-bit hash value from that state.

pre:
note:
Calling XXH3_64bits_digest() will not affect `statePtr`, so you can update,
digest, and update again.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH3_64bits_digest`](../hash.lm2#L2818):**

```lm2
hash\xxhash_modern\XXH3_64bits_digest(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6877](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6877)

Source: [xxhash.h:1342](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1342) · [xxhash.h:1358](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1358)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_digest](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1358)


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

**Call shape [`XXH3_64bits_internal`](../hash.lm2#L1430):**

```lm2
hash\xxhash_modern\XXH3_64bits_internal(input_input input_len input_seed64 input_secret input_secretLen input_f_hashLong)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6444](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6444)

Source: [xxhash.h:6444](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6444)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6444)


<a id="method-capi_e1a146a1d437ea73"></a>
## `XXH3_64bits_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset ( XXH_NOESCAPE XXH3_state_t * statePtr )
```

Resets an `XXH3_state_t` to begin a new hash.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
note:
- This function resets `statePtr` and generate a secret with default parameters.
- Call this function before `XXH3_64bits_update`().
- Digest will be equivalent to `XXH3_64bits()`.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH3_64bits_reset`](../hash.lm2#L2783):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6637)

Source: [xxhash.h:1250](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1250) · [xxhash.h:1269](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1269)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_reset](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1269)


<a id="method-capi_9d193616e3617606"></a>
## `XXH3_64bits_reset_withSecret`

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

Resets an `XXH3_state_t` with secret data to begin a new hash.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
note:
`secret` is referenced, it _must outlive_ the hash streaming session.

Similar to one-shot API, `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`,
and the quality of produced hash values depends on secret's entropy
(secret's content should look like a bunch of random bytes).
When in doubt about the randomness of a candidate `secret`,
consider employing `XXH3_generateSecret()` instead (see below).

see: `streaming_example` "Streaming Example"

**Call shape [`XXH3_64bits_reset_withSecret`](../hash.lm2#L1880):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecret(input_statePtr input_secret input_secretSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6646](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6646)

Source: [xxhash.h:1293](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1293) · [xxhash.h:1317](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1317)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_reset_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1317)


<a id="method-capi_9ee0059ba486dbb0"></a>
## `XXH3_64bits_reset_withSecretandSeed`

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

Resets an `XXH3_state_t` with secret data to begin a new hash.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

see: XXH3_64bits_withSecretandSeed(). Contract is identical.

**Call shape [`XXH3_64bits_reset_withSecretandSeed`](../hash.lm2#L1922):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(input_statePtr input_secret input_secretSize input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6669](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6669)

Source: [xxhash.h:2001](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2001) · [xxhash.h:2015](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2015)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_reset_withSecretandSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2015)


<a id="method-capi_7275c9571c507885"></a>
## `XXH3_64bits_reset_withSeed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH3_state_t` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH64_hash_t seed )
```

Resets an `XXH3_state_t` with 64-bit seed to begin a new hash.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
note:
- This function resets `statePtr` and generate a secret from `seed`.
- Call this function before `XXH3_64bits_update`().
- Digest will be equivalent to `XXH3_64bits_withSeed()`.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH3_64bits_reset_withSeed`](../hash.lm2#L1815):**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSeed(input_statePtr input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6657](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6657)

Source: [xxhash.h:1271](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1271) · [xxhash.h:1291](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1291)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_reset_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1291)


<a id="method-capi_9e4f9a416fc81057"></a>
## `XXH3_64bits_update`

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

Consumes a block of `input` to an `XXH3_state_t`.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

note: Call this to incrementally consume blocks of data.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH3_64bits_update`](../hash.lm2#L1852):**

```lm2
hash\xxhash_modern\XXH3_64bits_update(input_statePtr input_input input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6833](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6833)

Source: [xxhash.h:1319](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1319) · [xxhash.h:1340](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1340)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1340)


<a id="method-capi_31b006cbd328e87a"></a>
## `XXH3_64bits_withSecret`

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

Calculates 64-bit variant of XXH3 with a custom "secret".

**Result:** The calculated 64-bit XXH3 hash value.

pre:
The memory between `data` and `data` + `len` must be valid,
readable, contiguous memory. However, if `length` is `0`, `data` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

It's possible to provide any blob of bytes as a "secret" to generate the hash.
This makes it more difficult for an external actor to prepare an intentional collision.
The main condition is that `secretSize` *must* be large enough (>= `XXH3_SECRET_SIZE_MIN`).
However, the quality of the secret impacts the dispersion of the hash algorithm.
Therefore, the secret _must_ look like a bunch of random bytes.
Avoid "trivial" or structured data such as repeated sequences or a text document.
Whenever in doubt about the "randomness" of the blob of bytes,
consider employing `XXH3_generateSecret`() instead (see below).
It will generate a proper high entropy secret derived from the blob of bytes.
Another advantage of using XXH3_generateSecret() is that
it guarantees that all bits within the initial blob of bytes
will impact every bit of the output.
This is not necessarily the case when using the blob of bytes directly
because, when hashing _small_ inputs, only a portion of the secret is employed.

see: `single_shot_example` "Single Shot Example" for an example.

**Call shape [`XXH3_64bits_withSecret`](../hash.lm2#L2098):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecret(input_data input_len input_secret input_secretSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6476](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6476)

Source: [xxhash.h:1186](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1186) · [xxhash.h:1218](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1218)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1218)


<a id="method-capi_310372fd73f87f1f"></a>
## `XXH3_64bits_withSecretandSeed`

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

Calculates 64/128-bit seeded variant of XXH3 hash of `data.`

**Native result:** `XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_64bits_withSecretandSeed`](../hash.lm2#L2130):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecretandSeed(input_data input_len input_secret input_secretSize input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6489](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6489)

Source: [xxhash.h:1942](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1942) · [xxhash.h:1977](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1977)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_withSecretandSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1977)


<a id="method-capi_01157d8d3937b2a3"></a>
## `XXH3_64bits_withSeed`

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

Calculates 64-bit seeded variant of XXH3 hash of `input.`

**Result:** The calculated 64-bit XXH3 hash value.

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

**Call shape [`XXH3_64bits_withSeed`](../hash.lm2#L2045):**

```lm2
hash\xxhash_modern\XXH3_64bits_withSeed(input_input input_length input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6483](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6483)

Source: [xxhash.h:1151](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1151) · [xxhash.h:1175](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1175)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_64bits_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1175)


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

**Call shape [`XXH3_accumulate_512_avx2`](../hash.lm2#L2399):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx2(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5142](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5142)

Source: [xxhash.h:5142](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5142)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_avx2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5142)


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

**Call shape [`XXH3_accumulate_512_avx512`](../hash.lm2#L2412):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx512(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5039](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5039)

Source: [xxhash.h:5039](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5039)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_avx512](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5039)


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

**Call shape [`XXH3_accumulate_512_lasx`](../hash.lm2#L2437):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lasx(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5822](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5822)

Source: [xxhash.h:5822](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5822)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_lasx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5822)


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

**Call shape [`XXH3_accumulate_512_lsx`](../hash.lm2#L2444):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lsx(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5758](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5758)

Source: [xxhash.h:5758](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5758)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_lsx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5758)


<a id="method-capi_b90b02e689959003"></a>
## `XXH3_accumulate_512_neon`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

The bulk processing loop for NEON and WASM SIMD128.

The NEON code path is actually partially scalar when running on AArch64. This
is to optimize the pipelining and can have up to 15% speedup depending on the
CPU, and it also mitigates some GCC codegen issues.

**Native result:** `XXH_FORCE_INLINE void`.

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

**Call shape [`XXH3_accumulate_512_neon`](../hash.lm2#L2452):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_neon(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5391)

Source: [xxhash.h:5366](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5366) · [xxhash.h:5391](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5391)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_neon](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5391)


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

**Call shape [`XXH3_accumulate_512_rvv`](../hash.lm2#L2459):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_rvv(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5894](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5894)

Source: [xxhash.h:5894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5894)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_rvv](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5894)


<a id="method-capi_69c5d7cbfa131357"></a>
## `XXH3_accumulate_512_scalar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `input` | `const_void_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

Processes a 64 byte block of data using the scalar path.

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_accumulate_512_scalar`](../hash.lm2#L2467):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_scalar(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6073](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6073)

Source: [xxhash.h:6068](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6068) · [xxhash.h:6073](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6073)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_scalar](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6073)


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

**Call shape [`XXH3_accumulate_512_sse2`](../hash.lm2#L2425):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sse2(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5248](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5248)

Source: [xxhash.h:5248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5248)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_sse2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5248)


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

**Call shape [`XXH3_accumulate_512_sve`](../hash.lm2#L2474):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sve(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5648](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5648)

Source: [xxhash.h:5648](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5648)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_sve](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5648)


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

**Call shape [`XXH3_accumulate_512_vsx`](../hash.lm2#L2481):**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_vsx(input_acc input_input input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5578](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5578)

Source: [xxhash.h:5578](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5578)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_512_vsx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5578)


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

**Call shape [`XXH3_accumulate_sve`](../hash.lm2#L2606):**

```lm2
hash\xxhash_modern\XXH3_accumulate_sve(input_acc input_input input_secret input_nbStripes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5688](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5688)

Source: [xxhash.h:5688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5688)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_accumulate_sve](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5688)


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

**Call shape [`XXH3_combine16`](../hash.lm2#L2197):**

```lm2
hash\xxhash_modern\XXH3_combine16(input_dst input_h128)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7451)

Source: [xxhash.h:7451](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7451)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_combine16](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7451)


<a id="method-capi_e7984b148d43d0c5"></a>
## `XXH3_consumeStripes`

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

**LMX result type:** `@const_xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH3_consumeStripes ( xxh_u64 * XXH_RESTRICT acc , size_t * XXH_RESTRICT nbStripesSoFarPtr , size_t nbStripesPerBlock , const xxh_u8 * XXH_RESTRICT input , size_t nbStripes , const xxh_u8 * XXH_RESTRICT secret , size_t secretLimit , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

Processes a large input for XXH3_update() and XXH3_digest_long().

Unlike XXH3_hashLong_internal_loop(), this can process data that overlaps a block.

**Result:** Pointer past the end of `input` after processing

**Call shape [`XXH3_consumeStripes`](../hash.lm2#L2655):**

```lm2
hash\xxhash_modern\XXH3_consumeStripes(input_acc input_nbStripesSoFarPtr input_nbStripesPerBlock input_input input_nbStripes input_secret input_secretLimit input_f_acc input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6697](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6697)

Source: [xxhash.h:6679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6679) · [xxhash.h:6697](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6697)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_consumeStripes](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6697)


<a id="method-capi_4653973ef0bd52e4"></a>
## `XXH3_copyState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst_state` | `@XXH_NOESCAPE_XXH3_state_t` | The state to copy to. |
| `src_state` | `@XXH_NOESCAPE_const_XXH3_state_t` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH3_copyState ( XXH_NOESCAPE XXH3_state_t * dst_state , XXH_NOESCAPE const XXH3_state_t * src_state )
```

Copies one `XXH3_state_t` to another.

dst_state and `src_state` must not be `NULL` and must not overlap.

**Native result:** `void`.

pre:

**Call shape [`XXH3_copyState`](../hash.lm2#L1827):**

```lm2
hash\xxhash_modern\XXH3_copyState(input_dst_state input_src_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6603](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6603)

Source: [xxhash.h:1240](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1240) · [xxhash.h:1248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1248)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_copyState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1248)


<a id="method-capi_1a9533d99101ec50"></a>
## `XXH3_createState`

### Arguments

No arguments.

**LMX result type:** `@XXH_MALLOCF_XXH3_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH3_state_t * XXH3_createState ( void )
```

**Native result:** `XXH_MALLOCF XXH3_state_t *`.

**Call shape [`XXH3_createState`](../hash.lm2#L2720):**

```lm2
hash\xxhash_modern\XXH3_createState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [xxhash.h:6575](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6575)

Source: [xxhash.h:1237](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_createState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1237)


<a id="method-capi_3a591be4f0b84629"></a>
## `XXH3_digest_long`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `@XXH64_hash_t` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `state` | `@const_XXH3_state_t` | Streaming XXH3 state containing accumulators, buffered input, total byte count and secret selection. † |
| `secret` | `const_uchar_ptr` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_digest_long ( XXH64_hash_t * acc , const XXH3_state_t * state , const unsigned char * secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_digest_long`](../hash.lm2#L1781):**

```lm2
hash\xxhash_modern\XXH3_digest_long(input_acc input_state input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6840)

Source: [xxhash.h:6840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6840)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_digest_long](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6840)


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

**Call shape [`XXH3_freeState`](../hash.lm2#L2752):**

```lm2
hash\xxhash_modern\XXH3_freeState(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6595](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6595)

Source: [xxhash.h:1238](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1238) · [xxhash.h:6587](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L6587)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_freeState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1238)


<a id="method-capi_8cc758caf46133f6"></a>
## `XXH3_generateSecret`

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

Derive a high-entropy secret from any user-defined content, named customSeed.

XXH3_128bits_reset_withSecret() and `XXH3_64bits_reset_withSecret`()
are part of this list. They all accept a `secret` parameter
which must be large enough for implementation reasons (>= `XXH3_SECRET_SIZE_MIN`)
_and_ feature very high entropy (consist of random-looking bytes).
These conditions can be a high bar to meet, so `XXH3_generateSecret`() can
be employed to ensure proper quality.

customSeed can be anything. It can have any size, even small ones,
and its content can be anything, even "poor entropy" sources such as a bunch
of zeroes. The resulting `secret` will nonetheless provide all required qualities.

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

pre:
- `secretSize` must be >= `XXH3_SECRET_SIZE_MIN`
- When `customSeedSize` > 0, supplying NULL as customSeed is undefined behavior.

Example code:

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

Example included in the pinned source documentation; not executed here.

**Call shape [`XXH3_generateSecret`](../hash.lm2#L2186):**

```lm2
hash\xxhash_modern\XXH3_generateSecret(input_secretBuffer input_secretSize input_customSeed input_customSeedSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7459)

Source: [xxhash.h:1837](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1837) · [xxhash.h:1895](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1895)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_generateSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1895)


<a id="method-capi_5022c866a9fdd82d"></a>
## `XXH3_generateSecret_fromSeed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `secretBuffer` | `@XXH_NOESCAPE_void` | A writable buffer of `XXH3_SECRET_DEFAULT_SIZE` bytes |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably.  The generated secret can be used in combination with `*_withSecret()` and `_withSecretandSeed()` variants.  Example C++ `std::string` hash class: |

```c
XXH_PUBLIC_API void XXH3_generateSecret_fromSeed ( XXH_NOESCAPE void * secretBuffer , XXH64_hash_t seed )
```

Generate the same secret as the _withSeed() variants.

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

Example included in the pinned source documentation; not executed here.

**Call shape [`XXH3_generateSecret_fromSeed`](../hash.lm2#L2162):**

```lm2
hash\xxhash_modern\XXH3_generateSecret_fromSeed(input_secretBuffer input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7504)

Source: [xxhash.h:1897](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1897) · [xxhash.h:1935](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1935)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_generateSecret_fromSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1935)


<a id="method-capi_02d8281e49532d2b"></a>
## `XXH3_hashLong_128b_default`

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

It's important for performance that XXH3_hashLong() is not inlined.

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_hashLong_128b_default`](../hash.lm2#L1410):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_default(input_input input_len input_seed64 input_secret input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7208)

Source: [xxhash.h:7204](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7204) · [xxhash.h:7208](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7208)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_128b_default](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7208)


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

**Call shape [`XXH3_hashLong_128b_internal`](../hash.lm2#L1530):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7189](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7189)

Source: [xxhash.h:7189](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7189)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_128b_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7189)


<a id="method-capi_7f263453e6c959d1"></a>
## `XXH3_hashLong_128b_withSecret`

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

It's important for performance to pass `secretLen` (when it's static) to the compiler, so that it can properly optimize the vectorized loop.

When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE
breaks -Og, this is XXH_NO_INLINE.

**Native result:** `XXH3_WITH_SECRET_INLINE XXH128_hash_t`.

**Call shape [`XXH3_hashLong_128b_withSecret`](../hash.lm2#L1392):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7225)

Source: [xxhash.h:7217](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7217) · [xxhash.h:7225](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7225)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_128b_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7225)


<a id="method-capi_3fb5303517e81f0f"></a>
## `XXH3_hashLong_128b_withSeed`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed64` | `XXH64_hash_t` | 64-bit seed selecting this hash's initial mixing values. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Compatibility argument ignored because this variant derives a secret from its seed. † |
| `secretLen` | `size_t` | Length or extent of the data referenced by `secret`. † |

**LMX result type:** `XXH128_hash_t`.

```c
XXH_NO_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

It's important for performance that XXH3_hashLong is not inlined.

**Native result:** `XXH_NO_INLINE XXH128_hash_t`.

**Call shape [`XXH3_hashLong_128b_withSeed`](../hash.lm2#L1630):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input_input input_len input_seed64 input_secret input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7256](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7256)

Source: [xxhash.h:7252](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7252) · [xxhash.h:7256](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7256)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_128b_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7256)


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

**Call shape [`XXH3_hashLong_128b_withSeed_internal`](../hash.lm2#L1372):**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input_input input_len input_seed64 input_f_acc input_f_scramble input_f_initSec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7235)

Source: [xxhash.h:7235](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7235)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_128b_withSeed_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7235)


<a id="method-capi_0846ae7fdf1b4dcf"></a>
## `XXH3_hashLong_64b_default`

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

It's preferable for performance that XXH3_hashLong is not inlined, as it results in a smaller function for small data, easier to the instruction cache. Note that inside this no_inline function, we do inline the internal loop, and provide a statically defined secret size to allow optimization of vector loop.

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_default`](../hash.lm2#L1472):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_default(input_input input_len input_seed64 input_secret input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6389](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6389)

Source: [xxhash.h:6382](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6382) · [xxhash.h:6389](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6389)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_64b_default](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6389)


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

**Call shape [`XXH3_hashLong_64b_internal`](../hash.lm2#L1510):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_internal(input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6352](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6352)

Source: [xxhash.h:6352](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6352)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_64b_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6352)


<a id="method-capi_76e4fd68840a20c2"></a>
## `XXH3_hashLong_64b_withSecret`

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

It's important for performance to transmit secret's size (when it's static) so that the compiler can properly optimize the vectorized loop. This makes a big performance difference for "medium" keys (<1 KB) when using AVX instruction set. When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE breaks -Og, this is XXH_NO_INLINE.

**Native result:** `XXH3_WITH_SECRET_INLINE XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_withSecret`](../hash.lm2#L1452):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input_input input_len input_seed64 input_secret input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6375](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6375)

Source: [xxhash.h:6367](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6367) · [xxhash.h:6375](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6375)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_64b_withSecret](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6375)


<a id="method-capi_4dde472568b38433"></a>
## `XXH3_hashLong_64b_withSeed`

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

It's important for performance that XXH3_hashLong is not inlined.

**Native result:** `XXH_NO_INLINE XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_withSeed`](../hash.lm2#L1490):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input_input input_len input_seed input_secret input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6431](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6431)

Source: [xxhash.h:6427](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6427) · [xxhash.h:6431](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6431)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_64b_withSeed](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6431)


<a id="method-capi_7f1d4dd4cfe24ed5"></a>
## `XXH3_hashLong_64b_withSeed_internal`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `const_void_ptr` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |
| `f_acc` | `XXH3_f_accumulate` | Selected scalar or vectorized implementation for accumulating input stripes. † |
| `f_scramble` | `XXH3_f_scrambleAcc` | Selected implementation for scrambling the accumulator lanes between blocks. † |
| `f_initSec` | `XXH3_f_initCustomSecret` | Selected implementation for deriving a custom secret from the seed. † |

**LMX result type:** `XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed_internal ( const void * input , size_t len , XXH64_hash_t seed , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

Generate a custom key based on alteration of default XXH3_kSecret with the seed, and then use this key for long mode hashing.

This operation is decently fast but nonetheless costs a little bit of time.
Try to avoid it whenever possible (typically when seed==0).

It's important for performance that XXH3_hashLong is not inlined. Not sure
why (uop cache maybe?), but the difference is large and easily measurable.

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Call shape [`XXH3_hashLong_64b_withSeed_internal`](../hash.lm2#L1591):**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input_input input_len input_seed input_f_acc input_f_scramble input_f_initSec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6408](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6408)

Source: [xxhash.h:6396](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6396) · [xxhash.h:6408](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6408)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_64b_withSeed_internal](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6408)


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

**Call shape [`XXH3_hashLong_internal_loop`](../hash.lm2#L2627):**

```lm2
hash\xxhash_modern\XXH3_hashLong_internal_loop(input_acc input_input input_len input_secret input_secretSize input_f_acc input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6272](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6272)

Source: [xxhash.h:6272](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6272)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_hashLong_internal_loop](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6272)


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

**Call shape [`XXH3_initCustomSecret_avx2`](../hash.lm2#L2522):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx2(input_customSecret input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5205](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5205)

Source: [xxhash.h:5205](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5205)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_initCustomSecret_avx2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5205)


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

**Call shape [`XXH3_initCustomSecret_avx512`](../hash.lm2#L2533):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx512(input_customSecret input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5112)

Source: [xxhash.h:5112](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5112)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_initCustomSecret_avx512](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5112)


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

**Call shape [`XXH3_initCustomSecret_rvv`](../hash.lm2#L2554):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_rvv(input_customSecret input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5969](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5969)

Source: [xxhash.h:5969](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5969)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_initCustomSecret_rvv](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5969)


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

**Call shape [`XXH3_initCustomSecret_scalar`](../hash.lm2#L2560):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_scalar(input_customSecret input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6131](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6131)

Source: [xxhash.h:6131](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6131)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_initCustomSecret_scalar](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6131)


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

**Call shape [`XXH3_initCustomSecret_sse2`](../hash.lm2#L2544):**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_sse2(input_customSecret input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:5312](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5312)

Source: [xxhash.h:5312](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5312)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_initCustomSecret_sse2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5312)


<a id="method-capi_7dd0123d5a75a41e"></a>
## `XXH3_len_0to16_128b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_0to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

Assumption: `secret` size is >= XXH3_SECRET_SIZE_MIN

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_0to16_128b`](../hash.lm2#L2225):**

```lm2
hash\xxhash_modern\XXH3_len_0to16_128b(input_input input_len input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7045](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7045)

Source: [xxhash.h:7041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7041) · [xxhash.h:7045](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7045)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_0to16_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7045)


<a id="method-capi_1bb641face33291c"></a>
## `XXH3_len_0to16_64b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_0to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_0to16_64b`](../hash.lm2#L2267):**

```lm2
hash\xxhash_modern\XXH3_len_0to16_64b(input_input input_len input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4741](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4741)

Source: [xxhash.h:4741](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4741)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_0to16_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4741)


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

**Call shape [`XXH3_len_129to240_128b`](../hash.lm2#L1678):**

```lm2
hash\xxhash_modern\XXH3_len_129to240_128b(input_input input_len input_secret input_secretSize input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7120](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7120)

Source: [xxhash.h:7120](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7120)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_129to240_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7120)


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

**Call shape [`XXH3_len_129to240_64b`](../hash.lm2#L1704):**

```lm2
hash\xxhash_modern\XXH3_len_129to240_64b(input_input input_len input_secret input_secretSize input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4876)

Source: [xxhash.h:4876](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4876)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_129to240_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4876)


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

**Call shape [`XXH3_len_17to128_128b`](../hash.lm2#L1687):**

```lm2
hash\xxhash_modern\XXH3_len_17to128_128b(input_input input_len input_secret input_secretSize input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:7076](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-7076)

Source: [xxhash.h:7076](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7076)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_17to128_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7076)


<a id="method-capi_678646b6106d5e10"></a>
## `XXH3_len_17to128_64b`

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

For mid range keys, XXH3 uses a Mum-hash variant.

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_17to128_64b`](../hash.lm2#L1714):**

```lm2
hash\xxhash_modern\XXH3_len_17to128_64b(input_input input_len input_secret input_secretSize input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4840](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4840)

Source: [xxhash.h:4838](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4838) · [xxhash.h:4840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4840)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_17to128_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4840)


<a id="method-capi_88193e53ee1f0912"></a>
## `XXH3_len_1to3_128b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_1to3_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

========================================== XXH3 128 bits (a.k.a XXH128) ========================================== XXH3's 128-bit variant has better mixing and strength than the 64-bit variant, even without counting the significantly larger output size.

For example, extra steps are taken to mitigate the seed-dependent collisions
in 17-240 byte inputs (See XXH3_mix16B and XXH128_mix32B). Note that these
steps only mitigate, they do not eliminate the issue: see the DISCLAIMER
above XXH3_mix16B() for the cases that get through.

This strength naturally comes at the cost of some speed, especially on short
lengths. Note that longer hashes are about as fast as the 64-bit version
due to it using only a slight modification of the 64-bit loop.

XXH128 is also more oriented towards 64-bit machines. It is still extremely
fast for a _128-bit_ hash on 32-bit (it usually clears XXH64).

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_1to3_128b`](../hash.lm2#L2236):**

```lm2
hash\xxhash_modern\XXH3_len_1to3_128b(input_input input_len input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6914](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6914)

Source: [xxhash.h:6894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6894) · [xxhash.h:6914](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6914)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_1to3_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6914)


<a id="method-capi_cde1f4dee991ba72"></a>
## `XXH3_len_1to3_64b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_1to3_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

At very short lengths, there isn't enough input to fully hide secrets, or use the entire secret.

There is also only a limited amount of mixing we can do before significantly
impacting performance.

Therefore, we use different sections of the secret and always mix two secret
samples with an XOR. This should have no effect on performance on the
seedless or withSeed variants because everything _should_ be constant folded
by modern compilers.

The XOR mixing hides individual parts of the secret and increases entropy.

This adds an extra layer of strength for custom secrets.

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_1to3_64b`](../hash.lm2#L2276):**

```lm2
hash\xxhash_modern\XXH3_len_1to3_64b(input_input input_len input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4686](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4686)

Source: [xxhash.h:4669](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4669) · [xxhash.h:4686](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4686)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_1to3_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4686)


<a id="method-capi_437281d0da59dca0"></a>
## `XXH3_len_4to8_128b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_4to8_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_4to8_128b`](../hash.lm2#L2244):**

```lm2
hash\xxhash_modern\XXH3_len_4to8_128b(input_input input_len input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6943](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6943)

Source: [xxhash.h:6943](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6943)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_4to8_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6943)


<a id="method-capi_561892d5a185d67b"></a>
## `XXH3_len_4to8_64b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_4to8_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_4to8_64b`](../hash.lm2#L2284):**

```lm2
hash\xxhash_modern\XXH3_len_4to8_64b(input_input input_len input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4708](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4708)

Source: [xxhash.h:4708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4708)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_4to8_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4708)


<a id="method-capi_70ecacebdba8189f"></a>
## `XXH3_len_9to16_128b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH128_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_9to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape [`XXH3_len_9to16_128b`](../hash.lm2#L2252):**

```lm2
hash\xxhash_modern\XXH3_len_9to16_128b(input_input input_len input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6970](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6970)

Source: [xxhash.h:6970](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6970)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_9to16_128b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6970)


<a id="method-capi_5c48a76a328d1805"></a>
## `XXH3_len_9to16_64b`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `secret` | `@const_xxh_u8` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |
| `seed` | `XXH64_hash_t` | Seed mixed into the hash calculation. † |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_9to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape [`XXH3_len_9to16_64b`](../hash.lm2#L2292):**

```lm2
hash\xxhash_modern\XXH3_len_9to16_64b(input_input input_len input_secret input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4724](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4724)

Source: [xxhash.h:4724](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4724)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_len_9to16_64b](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4724)


<a id="method-capi_0c5cf4aec90544bc"></a>
## `XXH3_mix16B`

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

DISCLAIMER: the mid-size code path built on XXH3_mix16B() (lengths 17 to 240) has known collision weaknesses. XXH3 is a non-cryptographic hash: collision resistance is not one of its guarantees, and the seed (or custom secret) only makes intentional collisions *harder*, it is not a security boundary. These weaknesses are nonetheless documented here, so that users relying on a seed for a low per-pair collision probability know what to expect.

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

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH3_mix16B`](../hash.lm2#L1660):**

```lm2
hash\xxhash_modern\XXH3_mix16B(input_input input_secret input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4806](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4806)

Source: [xxhash.h:4751](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4751) · [xxhash.h:4806](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4806)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_mix16B](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4806)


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

**Call shape [`XXH3_mix2Accs`](../hash.lm2#L1642):**

```lm2
hash\xxhash_modern\XXH3_mix2Accs(input_acc input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6305](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6305)

Source: [xxhash.h:6305](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6305)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_mix2Accs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6305)


<a id="method-capi_6448734258aaab42"></a>
## `XXH3_scalarRound`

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

Scalar round for `XXH3_accumulate_512_scalar`().

This is extracted to its own function because the NEON path uses a combination
of NEON and scalar.

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_scalarRound`](../hash.lm2#L2510):**

```lm2
hash\xxhash_modern\XXH3_scalarRound(input_acc input_input input_secret input_lane)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6050](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6050)

Source: [xxhash.h:6042](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6042) · [xxhash.h:5359](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5359)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scalarRound](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5359)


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

**Call shape [`XXH3_scalarScrambleRound`](../hash.lm2#L2494):**

```lm2
hash\xxhash_modern\XXH3_scalarScrambleRound(input_acc input_secret input_lane)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6099](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6099)

Source: [xxhash.h:5363](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5363)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scalarScrambleRound](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5363)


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

**Implementation in header:** [xxhash.h:5177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5177)

Source: [xxhash.h:5177](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5177)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_avx2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5177)


<a id="method-capi_b727f5634931d72b"></a>
## `XXH3_scrambleAcc_avx512`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_scrambleAcc_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

XXH3_scrambleAcc: Scrambles the accumulators to improve mixing.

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

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 XXH3_ACCUMULATE_TEMPLATE ( avx512 ) XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Call form `XXH3_scrambleAcc_avx512`:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

**Implementation in header:** [xxhash.h:5089](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5089)

Source: [xxhash.h:5067](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5067) · [xxhash.h:5089](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5089)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_avx512](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5089)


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

**Implementation in header:** [xxhash.h:5856](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5856)

Source: [xxhash.h:5856](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5856)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_lasx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5856)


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

**Implementation in header:** [xxhash.h:5792](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5792)

Source: [xxhash.h:5792](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5792)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_lsx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5792)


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

**Implementation in header:** [xxhash.h:5519](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5519)

Source: [xxhash.h:5519](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5519)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_neon](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5519)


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

**Implementation in header:** [xxhash.h:5939](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5939)

Source: [xxhash.h:5939](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5939)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_rvv](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5939)


<a id="method-capi_31f0167e709bb7ef"></a>
## `XXH3_scrambleAcc_scalar`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `void_ptr_XXH_RESTRICT` | In/out array of 64-bit hash-accumulator lanes used for stripe mixing or final reduction. † |
| `secret` | `const_void_ptr_XXH_RESTRICT` | Noncryptographic secret/scrambling bytes mixed with input to diversify the hash. † |

```c
XXH_FORCE_INLINE void XXH3_scrambleAcc_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

Scrambles the accumulators after a large chunk has been read

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH3_scrambleAcc_scalar`](../hash.lm2#L2385):**

```lm2
hash\xxhash_modern\XXH3_scrambleAcc_scalar(input_acc input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6122](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6122)

Source: [xxhash.h:6117](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6117) · [xxhash.h:6122](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6122)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_scalar](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6122)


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

**Implementation in header:** [xxhash.h:5284](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5284)

Source: [xxhash.h:5284](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5284)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_sse2](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5284)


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

**Implementation in header:** [xxhash.h:5614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-5614)

Source: [xxhash.h:5614](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5614)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_scrambleAcc_vsx](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5614)


<a id="method-capi_7e40c7143c800e01"></a>
## `XXH3_update`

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

This function accepts f_acc and f_scramble as function pointers, making it possible to implement multiple variants with different acc & scramble stages. This is notably useful to implement multiple vector variants with different intrinsics.

**Native result:** `XXH_FORCE_INLINE XXH_errorcode`.

**Call shape [`XXH3_update`](../hash.lm2#L1352):**

```lm2
hash\xxhash_modern\XXH3_update(input_state input_input input_len input_f_acc input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6742](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6742)

Source: [xxhash.h:6737](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6737) · [xxhash.h:6742](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6742)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6742)


<a id="method-capi_91f925b5ad5e4c93"></a>
## `XXH3_update_regular`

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

Both XXH3_64bits_update and XXH3_128bits_update use this routine.

**Native result:** `XXH_NO_INLINE XXH_errorcode`.

**Call shape [`XXH3_update_regular`](../hash.lm2#L1894):**

```lm2
hash\xxhash_modern\XXH3_update_regular(input_state input_input input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:6825](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6825)

Source: [xxhash.h:6821](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6821) · [xxhash.h:6825](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6825)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH3_update_regular](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6825)


<a id="method-capi_9414e22b0fb42608"></a>
## `XXH64`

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

Calculates the 64-bit hash of `input` using xxHash64.

**Result:** The calculated 64-bit xxHash64 value.

pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

see: `single_shot_example` "Single Shot Example" for an example.

**Call shape [`XXH64`](../hash.lm2#L2054):**

```lm2
hash\xxhash_modern\XXH64(input_input input_length input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3705](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3705)

Source: [xxhash.h:893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L893) · [xxhash.h:909](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L909)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L909)


<a id="method-capi_500862020779b3c2"></a>
## `XXH64_canonicalFromHash`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst` | `@XXH_NOESCAPE_XXH64_canonical_t` | The `XXH64_canonical_t` pointer to be stored to. |
| `hash` | `XXH64_hash_t` | The `XXH64_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH_NOESCAPE XXH64_canonical_t * dst , XXH64_hash_t hash )
```

Converts an `XXH64_hash_t` to a big endian `XXH64_canonical_t`.

dst must not be `NULL`.

**Native result:** `void`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape [`XXH64_canonicalFromHash`](../hash.lm2#L1934):**

```lm2
hash\xxhash_modern\XXH64_canonicalFromHash(input_dst input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3819](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3819)

Source: [xxhash.h:1022](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1022) · [xxhash.h:1033](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1033)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_canonicalFromHash](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1033)


<a id="method-capi_6eb37a2d22285302"></a>
## `XXH64_consumeLong`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `xxh_u64_ptr_XXH_RESTRICT` | In/out accumulator lanes updated while consuming long input blocks. † |
| `input` | `xxh_u8_const_ptr_XXH_RESTRICT` | Input data consumed by the operation. † |
| `len` | `size_t` | Length of the input region in bytes. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `@const_xxh_u8`.

```c
XXH_FORCE_INLINE const xxh_u8 * XXH64_consumeLong ( xxh_u64 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

Consumes a block of data for XXH64().

**Result:** the end input pointer.

**Call shape [`XXH64_consumeLong`](../hash.lm2#L2673):**

```lm2
hash\xxhash_modern\XXH64_consumeLong(input_acc input_input input_len input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3564](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3564)

Source: [xxhash.h:3557](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3557) · [xxhash.h:3564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3564)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_consumeLong](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3564)


<a id="method-capi_f50f353f7d790d74"></a>
## `XXH64_copyState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dst_state` | `@XXH_NOESCAPE_XXH64_state_t` | The state to copy to. |
| `src_state` | `@const_XXH64_state_t` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH64_copyState ( XXH_NOESCAPE XXH64_state_t * dst_state , const XXH64_state_t * src_state )
```

Copies one `XXH64_state_t` to another.

dst_state and `src_state` must not be `NULL` and must not overlap.

**Native result:** `void`.

pre:

**Call shape [`XXH64_copyState`](../hash.lm2#L1976):**

```lm2
hash\xxhash_modern\XXH64_copyState(input_dst_state input_src_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3739](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3739)

Source: [xxhash.h:946](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L946) · [xxhash.h:954](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L954)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_copyState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L954)


<a id="method-capi_ad37dd8a3a733aff"></a>
## `XXH64_createState`

### Arguments

No arguments.

**LMX result type:** `@XXH_MALLOCF_XXH64_state_t`.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH64_state_t * XXH64_createState ( void )
```

Allocates an `XXH64_state_t`.

**Result:** An allocated pointer of `XXH64_state_t` on success.
`NULL` on failure.

note: Must be freed with XXH64_freeState().

see: `streaming_example` "Streaming Example"

**Call shape [`XXH64_createState`](../hash.lm2#L2730):**

```lm2
hash\xxhash_modern\XXH64_createState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [xxhash.h:3727](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3727)

Source: [xxhash.h:921](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L921) · [xxhash.h:931](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L931)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_createState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L931)


<a id="method-capi_0dc543cb77af2d6b"></a>
## `XXH64_digest`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_const_XXH64_state_t` | The state struct to calculate the hash from. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_digest ( XXH_NOESCAPE const XXH64_state_t * statePtr )
```

Returns the calculated hash value from an `XXH64_state_t`.

statePtr must not be `NULL`.

**Result:** The calculated 64-bit xxHash64 value from that state.

pre:
note:
Calling XXH64_digest() will not affect `statePtr`, so you can update,
digest, and update again.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH64_digest`](../hash.lm2#L2842):**

```lm2
hash\xxhash_modern\XXH64_digest(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3800](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3800)

Source: [xxhash.h:997](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L997) · [xxhash.h:1013](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1013)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_digest](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1013)


<a id="method-capi_d215c06bd00a4190"></a>
## `XXH64_endian_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `input` | `@const_xxh_u8` | , len , seed Directly passed from `XXH64`(). |
| `len` | `size_t` | Directly passed from `XXH64`(). (argument 2 of the source group `input, len, seed`). |
| `seed` | `xxh_u64` | Directly passed from `XXH64`(). (argument 3 of the source group `input, len, seed`). |
| `align` | `XXH_alignment` | Whether `input` is aligned. |

**LMX result type:** `XXH_PUREF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_endian_align ( const xxh_u8 * input , size_t len , xxh_u64 seed , XXH_alignment align )
```

The implementation for `XXH64`().

**Result:** The calculated hash.

**Call shape [`XXH64_endian_align`](../hash.lm2#L2326):**

```lm2
hash\xxhash_modern\XXH64_endian_align(input_input input_len input_seed input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3682](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3682)

Source: [xxhash.h:3673](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3673) · [xxhash.h:3682](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3682) · [xxhash.h:3677](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L3677)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_endian_align](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3682)


<a id="method-capi_6466829dba2afc95"></a>
## `XXH64_finalize`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `hash` | `xxh_u64` | The hash to finalize. |
| `ptr` | `@const_xxh_u8` | The pointer to the remaining input. |
| `len` | `size_t` | The remaining length, modulo 32. |
| `align` | `XXH_alignment` | Whether `ptr` is aligned. |

**LMX result type:** `XXH_STATIC_XXH_PUREF_xxh_u64`.

```c
XXH_STATIC XXH_PUREF xxh_u64 XXH64_finalize ( xxh_u64 hash , const xxh_u8 * ptr , size_t len , XXH_alignment align )
```

Processes the last 0-31 bytes of `ptr.`

There may be up to 31 bytes remaining to consume from the input.
This final stage will digest them to ensure that all input bytes are present
in the final mix.

**Result:** The finalized hash

see: XXH32_finalize().

**Call shape [`XXH64_finalize`](../hash.lm2#L2691):**

```lm2
hash\xxhash_modern\XXH64_finalize(input_hash input_ptr input_len input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3638](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3638)

Source: [xxhash.h:3622](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3622) · [xxhash.h:3638](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3638)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_finalize](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3638)


<a id="method-capi_c6cd13b317a9dea6"></a>
## `XXH64_freeState`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH64_state_t` | A pointer to an `XXH64_state_t` allocated with `XXH64_createState`(). |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )
```

Frees an `XXH64_state_t`.

**Result:** `XXH_OK`.

note: `statePtr` must be allocated with XXH64_createState().

see: `streaming_example` "Streaming Example"

**Call shape [`XXH64_freeState`](../hash.lm2#L2764):**

```lm2
hash\xxhash_modern\XXH64_freeState(input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3732](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3732)

Source: [xxhash.h:933](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L933) · [xxhash.h:944](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L944)

**Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_freeState](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L944)


<a id="method-capi_bb994af40cae9290"></a>
## `XXH64_hashFromCanonical`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `src` | `@XXH_NOESCAPE_const_XXH64_canonical_t` | The `XXH64_canonical_t` to convert. |

**LMX result type:** `XXH_PUREF_XXH64_hash_t`.

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_hashFromCanonical ( XXH_NOESCAPE const XXH64_canonical_t * src )
```

Converts an `XXH64_canonical_t` to a native `XXH64_hash_t`.

src must not be `NULL`.

**Result:** The converted hash.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape [`XXH64_hashFromCanonical`](../hash.lm2#L2830):**

```lm2
hash\xxhash_modern\XXH64_hashFromCanonical(input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3827](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3827)

Source: [xxhash.h:1035](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1035) · [xxhash.h:1047](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1047)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_hashFromCanonical](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1047)


<a id="method-capi_7ed2d2c8ea97a947"></a>
## `XXH64_initAccs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `@xxh_u64` | Destination array for the initialized hash-accumulator lanes. † |
| `seed` | `xxh_u64` | Seed mixed into the hash calculation. † |

```c
XXH_FORCE_INLINE void XXH64_initAccs ( xxh_u64 * acc , xxh_u64 seed )
```

Sets up the initial accumulator state for XXH64().

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape [`XXH64_initAccs`](../hash.lm2#L2350):**

```lm2
hash\xxhash_modern\XXH64_initAccs(input_acc input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3548)

Source: [xxhash.h:3543](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3543) · [xxhash.h:3548](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3548)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_initAccs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3548)


<a id="method-capi_b2d79ba51ae27877"></a>
## `XXH64_mergeAccs`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `acc` | `@const_xxh_u64` | Input accumulator lanes folded into the final combined hash state. † |

**LMX result type:** `XXH_PUREF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_mergeAccs ( const xxh_u64 * acc )
```

Merges the accumulator lanes together for XXH64()

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u64`.

**Call shape [`XXH64_mergeAccs`](../hash.lm2#L2902):**

```lm2
hash\xxhash_modern\XXH64_mergeAccs(input_acc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3600)

Source: [xxhash.h:3595](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3595) · [xxhash.h:3600](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3600)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_mergeAccs](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3600)


<a id="method-capi_e70bc7022925e138"></a>
## `XXH64_reset`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `statePtr` | `@XXH_NOESCAPE_XXH64_state_t` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

**LMX result type:** `XXH_errorcode`.

```c
XXH_PUBLIC_API XXH_errorcode XXH64_reset ( XXH_NOESCAPE XXH64_state_t * statePtr , XXH64_hash_t seed )
```

Resets an `XXH64_state_t` to begin a new hash.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
note: This function resets and seeds a state. Call it before `XXH64_update`().

see: `streaming_example` "Streaming Example"

**Call shape [`XXH64_reset`](../hash.lm2#L1948):**

```lm2
hash\xxhash_modern\XXH64_reset(input_statePtr input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3745](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3745)

Source: [xxhash.h:956](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L956) · [xxhash.h:972](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L972)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_reset](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L972)


<a id="method-capi_33d0039e2448633a"></a>
## `XXH64_update`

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

Consumes a block of `input` to an `XXH64_state_t`.

statePtr must not be `NULL`.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

pre:
pre:
The memory between `input` and `input` + `length` must be valid,
readable, contiguous memory. However, if `length` is `0`, `input` may be
`NULL`. In C++, this also must be *TriviallyCopyable*.

note: Call this to incrementally consume blocks of data.

see: `streaming_example` "Streaming Example"

**Call shape [`XXH64_update`](../hash.lm2#L1964):**

```lm2
hash\xxhash_modern\XXH64_update(input_statePtr input_input input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3755](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3755)

Source: [xxhash.h:974](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L974) · [xxhash.h:995](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L995)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH64_update](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L995)


<a id="method-capi_fc3a42549028395c"></a>
## `XXH_mult32to64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `x` | `xxh_u64` | , y Numbers to be multiplied |
| `y` | `xxh_u64` | Numbers to be multiplied (argument 2 of the source group `x, y`). |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_mult32to64 ( xxh_u64 x , xxh_u64 y )
```

Calculates a 32-bit to 64-bit long multiply.

Implemented as a macro.

Wraps `__emulu` on MSVC x86 because it tends to call `__allmul` when it doesn't
need to (but it shouldn't need to anyways, it is about 7 instructions to do
a 64x64 multiply...). Since we know that this will _always_ emit `MULL`, we
use that instead of the normal method.

If you are compiling for platforms like Thumb-1 and don't have a better option,
you may also want to write your own long multiply routine here.

**Result:** 64-bit product of the low 32 bits of `x` and `y.`

**Call shape [`XXH_mult32to64`](../hash.lm2#L3040):**

```lm2
hash\xxhash_modern\XXH_mult32to64(input_x input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4450)

Source: [xxhash.h:4433](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4433) · [xxhash.h:4450](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4450) · [xxhash.h:4446](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/xxhash/xxhash.h#L4446)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_mult32to64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4450)


<a id="method-capi_afa73e02fa14ab14"></a>
## `XXH_mult32to64_add64`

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

In XXH3_scalarRound(), GCC and Clang have a similar codegen issue, where they emit an excess mask and a full 64-bit multiply-add (MADD X-form).

While this might not seem like much, as AArch64 is a 64-bit architecture, only
big Cortex designs have a full 64-bit multiplier.

On the little cores, the smaller 32-bit multiplier is used, and full 64-bit
multiplies expand to 2-3 multiplies in microcode. This has a major penalty
of up to 4 latency cycles and 2 stall cycles in the multiply pipeline.

Thankfully, AArch64 still provides the 32-bit long multiply-add (UMADDL) which does
not have this penalty and does the mask automatically.

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH_mult32to64_add64`](../hash.lm2#L3027):**

```lm2
hash\xxhash_modern\XXH_mult32to64_add64(input_lhs input_rhs input_acc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [xxhash.h:6027](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6027) · [xxhash.h:6036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-6036)

Source: [xxhash.h:6012](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6012) · [xxhash.h:6027](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6027)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_mult32to64_add64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6027)


<a id="method-capi_07fa92b2f3cf2af4"></a>
## `XXH_readBE32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memPtr` | `const_void_ptr` | Input address of the fixed-width integer bytes to load in the specified byte order. † |

**LMX result type:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readBE32 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape [`XXH_readBE32`](../hash.lm2#L1211):**

```lm2
hash\xxhash_modern\XXH_readBE32(input_memPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [xxhash.h:2871](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2871) · [xxhash.h:2886](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2886)

Source: [xxhash.h:2871](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2871)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_readBE32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2871)


<a id="method-capi_2f5aee7c7a1cd1de"></a>
## `XXH_readBE64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memPtr` | `const_void_ptr` | Input address of the fixed-width integer bytes to load in the specified byte order. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readBE64 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH_readBE64`](../hash.lm2#L1226):**

```lm2
hash\xxhash_modern\XXH_readBE64(input_memPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [xxhash.h:3436](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3436) · [xxhash.h:3455](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3455)

Source: [xxhash.h:3436](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3436)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_readBE64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3436)


<a id="method-capi_5e1ac1ea1e2590ef"></a>
## `XXH_readLE32`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memPtr` | `const_void_ptr` | Input address of the fixed-width integer bytes to load in the specified byte order. † |

**LMX result type:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32 ( const void * memPtr )
```

XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

This is ideal for older compilers which don't inline memcpy.

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape [`XXH_readLE32`](../hash.lm2#L1217):**

```lm2
hash\xxhash_modern\XXH_readLE32(input_memPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [xxhash.h:2862](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2862) · [xxhash.h:2881](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2881)

Source: [xxhash.h:2855](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2855) · [xxhash.h:2862](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2862)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_readLE32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2862)


<a id="method-capi_804afe076de25b07"></a>
## `XXH_readLE32_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const_void_ptr` | Input address of the fixed-width integer bytes to load in the specified byte order. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `xxh_u32`.

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32_align ( const void * ptr , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape [`XXH_readLE32_align`](../hash.lm2#L1542):**

```lm2
hash\xxhash_modern\XXH_readLE32_align(input_ptr input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:2893](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2893)

Source: [xxhash.h:2893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2893)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_readLE32_align](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2893)


<a id="method-capi_fe72815877933aa8"></a>
## `XXH_readLE64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `memPtr` | `const_void_ptr` | Input address of the fixed-width integer bytes to load in the specified byte order. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64 ( const void * memPtr )
```

XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH_readLE64`](../hash.lm2#L1232):**

```lm2
hash\xxhash_modern\XXH_readLE64(input_memPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [xxhash.h:3423](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3423) · [xxhash.h:3450](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3450)

Source: [xxhash.h:3420](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3420) · [xxhash.h:3423](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3423)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_readLE64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3423)


<a id="method-capi_2f93d7b29162ead5"></a>
## `XXH_readLE64_align`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const_void_ptr` | Input address of the fixed-width integer bytes to load in the specified byte order. † |
| `align` | `XXH_alignment` | Selector indicating whether the input address satisfies the native-load alignment requirement. † |

**LMX result type:** `xxh_u64`.

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64_align ( const void * ptr , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape [`XXH_readLE64_align`](../hash.lm2#L1553):**

```lm2
hash\xxhash_modern\XXH_readLE64_align(input_ptr input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:3462](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-3462)

Source: [xxhash.h:3462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3462)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_readLE64_align](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3462)


<a id="method-capi_15cbd2784a41bcd1"></a>
## `XXH_vec_loadu`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const_void_ptr` | Input memory address from which the vector elements are loaded. † |

**LMX result type:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_loadu ( const void * ptr )
```

Performs an unaligned vector load and byte swaps it on big endian.

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape [`XXH_vec_loadu`](../hash.lm2#L1252):**

```lm2
hash\xxhash_modern\XXH_vec_loadu(input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4321](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4321)

Source: [xxhash.h:4318](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4318) · [xxhash.h:4321](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4321)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_vec_loadu](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4321)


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

**Call shape [`XXH_vec_mule`](../hash.lm2#L2994):**

```lm2
hash\xxhash_modern\XXH_vec_mule(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4355](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4355)

Source: [xxhash.h:4355](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4355)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_vec_mule](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4355)


<a id="method-capi_dd9e7909556c6d06"></a>
## `XXH_vec_mulo`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `a` | `xxh_u32x4` | Input vector supplying the even or odd 32-bit lanes selected by this multiplication. † |
| `b` | `xxh_u32x4` | Input vector supplying the even or odd 32-bit lanes selected by this multiplication. † |

**LMX result type:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mulo ( xxh_u32x4 a , xxh_u32x4 b )
```

Adapted from https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape [`XXH_vec_mulo`](../hash.lm2#L3001):**

```lm2
hash\xxhash_modern\XXH_vec_mulo(input_a input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4349](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4349)

Source: [xxhash.h:4348](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4348) · [xxhash.h:4349](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4349)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_vec_mulo](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4349)


<a id="method-capi_707a0b2461c70f17"></a>
## `XXH_vec_revb`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `val` | `xxh_u64x2` | Vector whose element byte order is reversed. † |

**LMX result type:** `xxh_u64x2`.

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_revb ( xxh_u64x2 val )
```

A polyfill for POWER9's vec_revb().

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape [`XXH_vec_revb`](../hash.lm2#L3071):**

```lm2
hash\xxhash_modern\XXH_vec_revb(input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4309](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4309)

Source: [xxhash.h:4306](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4306) · [xxhash.h:4309](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4309)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_vec_revb](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4309)


<a id="method-capi_040781edb2982009"></a>
## `XXH_versionNumber`

### Arguments

No arguments.

**LMX result type:** `XXH_CONSTF_unsigned`.

```c
XXH_PUBLIC_API XXH_CONSTF unsigned XXH_versionNumber ( void )
```

Obtains the xxHash version.

This is mostly useful when xxHash is compiled as a shared library,
since the returned value comes from the library, as opposed to header file.

**Result:** `XXH_VERSION_NUMBER` of the invoked library.

**Call shape [`XXH_versionNumber`](../hash.lm2#L2702):**

```lm2
hash\xxhash_modern\XXH_versionNumber()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

**Implementation in header:** [xxhash.h:2907](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-2907)

Source: [xxhash.h:555](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L555) · [xxhash.h:563](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L563)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_versionNumber](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L563)


<a id="method-capi_6dd2b3652beba0d0"></a>
## `XXH_vld1q_u64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `ptr` | `const_void_ptr` | Input memory address from which the vector elements are loaded. † |

**LMX result type:** `uint64x2_t`.

```c
XXH_FORCE_INLINE uint64x2_t XXH_vld1q_u64 ( void const * ptr )
```

`vld1q_u64` but faster and alignment-safe.

On AArch64, unaligned access is always safe, but on ARMv7-a, it is only
*conditionally* safe (`vld1` has an alignment bit like `movdq[ua]` in x86).

GCC for AArch64 sees `vld1q_u8` as an intrinsic instead of a load, so it
prohibits load-store optimizations. Therefore, a direct dereference is used.

Otherwise, `vld1q_u8` is used with `vreinterpretq_u8_u64` to do a safe
unaligned load.

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Call shape [`XXH_vld1q_u64`](../hash.lm2#L1242):**

```lm2
hash\xxhash_modern\XXH_vld1q_u64(input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [xxhash.h:4148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4148) · [xxhash.h:4153](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4153)

Source: [xxhash.h:4134](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4134) · [xxhash.h:4148](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4148)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_vld1q_u64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4148)


<a id="method-capi_0c78c5dff01fe1c6"></a>
## `XXH_vmlal_high_u32`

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

XXH_vmlal_low_u32 Assume the compiler converts this to vmlal_high_u32 on aarch64

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Call shape [`XXH_vmlal_high_u32`](../hash.lm2#L2365):**

```lm2
hash\xxhash_modern\XXH_vmlal_high_u32(input_acc input_lhs input_rhs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [xxhash.h:4176](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4176) · [xxhash.h:4191](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4191)

Source: [xxhash.h:4188](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4188) · [xxhash.h:4176](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4176)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_vmlal_high_u32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4176)


<a id="method-capi_d326d9fed76989a1"></a>
## `XXH_vmlal_low_u32`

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

`vmlal_u32` on low and high halves of a vector.

This is a workaround for AArch64 GCC < 11 which implemented arm_neon.h with
inline assembly and were therefore incapable of merging the `vget_{low, high}_u32`
with `vmlal_u32`.

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Call shape [`XXH_vmlal_low_u32`](../hash.lm2#L2373):**

```lm2
hash\xxhash_modern\XXH_vmlal_low_u32(input_acc input_lhs input_rhs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header — source variants:** [xxhash.h:4169](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4169) · [xxhash.h:4184](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4184)

Source: [xxhash.h:4159](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4159) · [xxhash.h:4169](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4169)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_vmlal_low_u32](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4169)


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

**Call shape [`XXH_writeLE64`](../hash.lm2#L2208):**

```lm2
hash\xxhash_modern\XXH_writeLE64(input_dst input_v64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4987](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4987)

Source: [xxhash.h:4987](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4987)

**Further reading:** [DevDocs: Array declaration (related C representation)](https://devdocs.io/c/language/array) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_writeLE64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4987)


<a id="method-capi_158afc6641faedb2"></a>
## `XXH_xorshift64`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `v64` | `xxh_u64` | Input word combined by XOR with its shifted copy. † |
| `shift` | `int` | Number of bits by which the input word is shifted before XOR. † |

**LMX result type:** `XXH_CONSTF_xxh_u64`.

```c
XXH_FORCE_INLINE XXH_CONSTF xxh_u64 XXH_xorshift64 ( xxh_u64 v64 , int shift )
```

Seems to produce slightly better code on GCC for some reason.

**Native result:** `XXH_FORCE_INLINE XXH_CONSTF xxh_u64`.

**Call shape [`XXH_xorshift64`](../hash.lm2#L2591):**

```lm2
hash\xxhash_modern\XXH_xorshift64(input_v64 input_shift)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**Implementation in header:** [xxhash.h:4618](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fxxhash%2Fxxhash.h&lang=en#line-4618)

Source: [xxhash.h:4617](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4617) · [xxhash.h:4618](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4618)

**Further reading:** [DevDocs: Arithmetic and bitwise operators (related C reference)](https://devdocs.io/c/language/operator_arithmetic) · [Wikipedia: Hash function](https://en.wikipedia.org/wiki/Hash_function) · [Repository: xxhash_modern: XXH_xorshift64](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4618)
