# text_hash_extra:xxhash_modern — method reference

Pinned source version: `0.8.4`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_7da40c924800d3bd"></a>
## `XXH128`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `len` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash's output predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH128(data := input_data; len := input_len; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1815](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1815) · [xxhash.h:1831](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1831)


<a id="method-capi_a977de4c77947022"></a>
## `XXH128_canonicalFromHash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `XXH_NOESCAPE XXH128_canonical_t *` | The `XXH128_canonical_t` pointer to be stored to. |
| `hash` | `XXH128_hash_t` | The `XXH128_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH128_canonicalFromHash ( XXH_NOESCAPE XXH128_canonical_t * dst , XXH128_hash_t hash )
```

Converts an `XXH128_hash_t` to a big endian `XXH128_canonical_t`.

dst must not be `NULL`.

**Native result:** `void`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH128_canonicalFromHash(dst := input_dst; hash := input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1601](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1601) · [xxhash.h:1611](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1611)


<a id="method-capi_82050e4386a73973"></a>
## `XXH128_cmp`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h128_1` | `XXH_NOESCAPE const void *` | Left-hand side value |
| `h128_2` | `XXH_NOESCAPE const void *` | Right-hand side value |

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_cmp ( XXH_NOESCAPE const void * h128_1 , XXH_NOESCAPE const void * h128_2 )
```

Compares two `XXH128_hash_t`

This comparator is compatible with stdlib's `qsort()`/`bsearch()`.

**Result:** >0 if `h128_1`  > `h128_2`
=0 if `h128_1` == `h128_2`
<0 if `h128_1`  < `h128_2`

**Call shape:**

```lm2
hash\xxhash_modern\XXH128_cmp(h128_1 := input_h128_1; h128_2 := input_h128_2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1582](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1582) · [xxhash.h:1594](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1594)


<a id="method-capi_f83924b708b24616"></a>
## `XXH128_hashFromCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `XXH_NOESCAPE const XXH128_canonical_t *` | The `XXH128_canonical_t` to convert. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH128_hashFromCanonical ( XXH_NOESCAPE const XXH128_canonical_t * src )
```

Converts an `XXH128_canonical_t` to a native `XXH128_hash_t`.

src must not be `NULL`.

**Result:** The converted hash.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH128_hashFromCanonical(src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1613](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1613) · [xxhash.h:1624](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1624)


<a id="method-capi_b00a50d9054b3b6e"></a>
## `XXH128_isEqual`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `h1` | `XXH128_hash_t` | The 128-bit hash value. |
| `h2` | `XXH128_hash_t` | Another 128-bit hash value. |

```c
XXH_PUBLIC_API XXH_PUREF int XXH128_isEqual ( XXH128_hash_t h1 , XXH128_hash_t h2 )
```

Check equality of two XXH128_hash_t values

**Result:** `1` if `h1` and `h2` are equal.
`0` if they are not.

**Call shape:**

```lm2
hash\xxhash_modern\XXH128_isEqual(h1 := input_h1; h2 := input_h2)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1571](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1571) · [xxhash.h:1580](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1580)


<a id="method-capi_53d980204113a47b"></a>
## `XXH128_mix32B`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `XXH128_hash_t` | Parameter of the source C declaration. |
| `input_1` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `input_2` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH128_hash_t XXH128_mix32B ( XXH128_hash_t acc , const xxh_u8 * input_1 , const xxh_u8 * input_2 , const xxh_u8 * secret , XXH64_hash_t seed )
```

A bit slower than XXH3_mix16B, but handles multiply by zero better.

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH128_mix32B(acc := input_acc; input_1 := input_input_1; input_2 := input_input_2; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7060](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7060) · [xxhash.h:7064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7064)


<a id="method-capi_327485432ae5d732"></a>
## `XXH32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |
| `seed` | `XXH32_hash_t` | The 32-bit seed to alter the hash's output predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH32(input := input_input; length := input_length; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:628](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L628) · [xxhash.h:644](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L644)


<a id="method-capi_f930caf481ee0e13"></a>
## `XXH32_canonicalFromHash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `XXH32_canonical_t *` | The `XXH32_canonical_t` pointer to be stored to. |
| `hash` | `XXH32_hash_t` | The `XXH32_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH32_canonicalFromHash ( XXH32_canonical_t * dst , XXH32_hash_t hash )
```

Converts an `XXH32_hash_t` to a big endian `XXH32_canonical_t`.

dst must not be `NULL`.

**Native result:** `void`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_canonicalFromHash(dst := input_dst; hash := input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:759](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L759) · [xxhash.h:770](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L770)


<a id="method-capi_5218d1d4ff9231ce"></a>
## `XXH32_consumeLong`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `xxh_u32 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `xxh_u8 const * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `align` | `XXH_alignment` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE const xxh_u8 * XXH32_consumeLong ( xxh_u32 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

Consumes a block of data for XXH32().

**Result:** the end input pointer.

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_consumeLong(acc := input_acc; input := input_input; len := input_len; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3030](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3030) · [xxhash.h:3037](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3037)


<a id="method-capi_f0ff099a1bef78b9"></a>
## `XXH32_copyState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst_state` | `XXH32_state_t *` | The state to copy to. |
| `src_state` | `const XXH32_state_t *` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH32_copyState ( XXH32_state_t * dst_state , const XXH32_state_t * src_state )
```

Copies one `XXH32_state_t` to another.

dst_state and `src_state` must not be `NULL` and must not overlap.

**Native result:** `void`.

pre:

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_copyState(dst_state := input_dst_state; src_state := input_src_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:680](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L680) · [xxhash.h:688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L688)


<a id="method-capi_5f5baa759e6ce78c"></a>
## `XXH32_createState`

### Arguments

No arguments.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH32_state_t * XXH32_createState ( void )
```

Allocates an `XXH32_state_t`.

**Result:** An allocated pointer of `XXH32_state_t` on success.
`NULL` on failure.

note: Must be freed with XXH32_freeState().

see: `streaming_example` "Streaming Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_createState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [xxhash.h:656](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L656) · [xxhash.h:666](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L666)


<a id="method-capi_b75898e006e14d91"></a>
## `XXH32_digest`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `const XXH32_state_t *` | The state struct to calculate the hash from. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_digest(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:731](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L731) · [xxhash.h:747](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L747)


<a id="method-capi_4857118e968f6b43"></a>
## `XXH32_endian_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed` | `xxh_u32` | Parameter of the source C declaration. |
| `align` | `XXH_alignment` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_endian_align ( const xxh_u8 * input , size_t len , xxh_u32 seed , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_endian_align(input := input_input; len := input_len; seed := input_seed; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3181](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3181)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07a17da11114e842"></a>
## `XXH32_freeState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH32_state_t *` | A pointer to an `XXH32_state_t` allocated with `XXH32_createState`(). |

```c
XXH_PUBLIC_API XXH_errorcode XXH32_freeState ( XXH32_state_t * statePtr )
```

Frees an `XXH32_state_t`.

**Result:** `XXH_OK`.

note: `statePtr` must be allocated with XXH32_createState().

see: `streaming_example` "Streaming Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_freeState(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:667](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L667) · [xxhash.h:679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L679)


<a id="method-capi_1a816a8a97e669ae"></a>
## `XXH32_hashFromCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `const XXH32_canonical_t *` | The `XXH32_canonical_t` to convert. |

```c
XXH_PUBLIC_API XXH_PUREF XXH32_hash_t XXH32_hashFromCanonical ( const XXH32_canonical_t * src )
```

Converts an `XXH32_canonical_t` to a native `XXH32_hash_t`.

src must not be `NULL`.

**Result:** The converted hash.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_hashFromCanonical(src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:772](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L772) · [xxhash.h:784](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L784)


<a id="method-capi_2ee85297ab4566e6"></a>
## `XXH32_initAccs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `xxh_u32 *` | Parameter of the source C declaration. |
| `seed` | `xxh_u32` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH32_initAccs ( xxh_u32 * acc , xxh_u32 seed )
```

Sets up the initial accumulator state for XXH32().

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_initAccs(acc := input_acc; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3016](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3016) · [xxhash.h:3021](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3021)


<a id="method-capi_e6443bdf92ae6edc"></a>
## `XXH32_mergeAccs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `const xxh_u32 *` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u32 XXH32_mergeAccs ( const xxh_u32 * acc )
```

Merges the accumulator lanes together for XXH32()

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u32`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_mergeAccs(acc := input_acc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3059](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3059) · [xxhash.h:3064](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3064)


<a id="method-capi_7ed9c99e4054dc25"></a>
## `XXH32_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH32_state_t *` | The state struct to reset. |
| `seed` | `XXH32_hash_t` | The 32-bit seed to alter the hash result predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_reset(statePtr := input_statePtr; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:690](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L690) · [xxhash.h:706](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L706)


<a id="method-capi_afd807ac54ad629a"></a>
## `XXH32_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH32_state_t *` | The state struct to update. |
| `input` | `const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH32_update(statePtr := input_statePtr; input := input_input; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L708) · [xxhash.h:729](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L729)


<a id="method-capi_43c05cb1f434a727"></a>
## `XXH3_128bits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits(data := input_data; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1380](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1380) · [xxhash.h:1398](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1398)


<a id="method-capi_9cd0c73b7a01d08f"></a>
## `XXH3_128bits_digest`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE const XXH3_state_t *` | The state struct to calculate the hash from. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_digest(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1549](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1549) · [xxhash.h:1564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1564)


<a id="method-capi_20769341237e24ab"></a>
## `XXH3_128bits_internal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed64` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretLen` | `size_t` | Parameter of the source C declaration. |
| `f_hl128` | `XXH3_hashLong128_f` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_128bits_internal ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong128_f f_hl128 )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_internal(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen; f_hl128 := input_f_hl128)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7268](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7268)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_c295a4eb7bfa9f71"></a>
## `XXH3_128bits_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | The state struct to reset. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_reset(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1462) · [xxhash.h:1480](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1480)


<a id="method-capi_32669b2540cba4e5"></a>
## `XXH3_128bits_reset_withSecret`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | The state struct to reset. |
| `secret` | `XXH_NOESCAPE const void *` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecret(statePtr := input_statePtr; secret := input_secret; secretSize := input_secretSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1502](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1502) · [xxhash.h:1524](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1524)


<a id="method-capi_beda811d0ec6b580"></a>
## `XXH3_128bits_reset_withSecretandSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | A pointer to an `XXH3_state_t` allocated with `XXH3_createState`(). |
| `secret` | `XXH_NOESCAPE const void *` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |
| `seed64` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSecretandSeed(statePtr := input_statePtr; secret := input_secret; secretSize := input_secretSize; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:2019](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2019) · [xxhash.h:2041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2041)


<a id="method-capi_c950430659a45a49"></a>
## `XXH3_128bits_reset_withSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_reset_withSeed(statePtr := input_statePtr; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1482](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1482) · [xxhash.h:1501](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1501)


<a id="method-capi_4eda636f720c2859"></a>
## `XXH3_128bits_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | The state struct to update. |
| `input` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_update(statePtr := input_statePtr; input := input_input; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1526](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1526) · [xxhash.h:1547](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1547)


<a id="method-capi_4795460fc2bc5511"></a>
## `XXH3_128bits_withSecret`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `len` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `secret` | `XXH_NOESCAPE const void *` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecret(data := input_data; len := input_len; secret := input_secret; secretSize := input_secretSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1419](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1419) · [xxhash.h:1446](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1446)


<a id="method-capi_25f409cf9aed049c"></a>
## `XXH3_128bits_withSecretandSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `XXH_NOESCAPE const void *` | The memory segment to be hashed, at least `len` bytes in size. |
| `length` | `size_t` | The length of `data`, in bytes. |
| `secret` | `XXH_NOESCAPE const void *` | The secret used to alter hash result predictably. |
| `secretSize` | `size_t` | The length of `secret`, in bytes (must be >= XXH3_SECRET_SIZE_MIN) |
| `seed64` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

```c
XXH_PUBLIC_API XXH_PUREF XXH128_hash_t XXH3_128bits_withSecretandSeed ( XXH_NOESCAPE const void * input , size_t length , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

Calculates 128-bit seeded variant of XXH3 hash of `data.`

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

see: XXH3_64bits_withSecretandSeed(): contract is the same.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_withSecretandSeed(input := input_input; length := input_length; secret := input_secret; secretSize := input_secretSize; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1981](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1981) · [xxhash.h:1996](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1996)


<a id="method-capi_c6ef21c21ae38a99"></a>
## `XXH3_128bits_withSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_128bits_withSeed(data := input_data; len := input_len; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1399](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1399) · [xxhash.h:1418](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1418)


<a id="method-capi_ef396c0b182c0973"></a>
## `XXH3_64bits`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits(input := input_input; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1127](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1127) · [xxhash.h:1149](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1149)


<a id="method-capi_51e31110af40536b"></a>
## `XXH3_64bits_digest`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE const XXH3_state_t *` | The state struct to calculate the hash from. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_digest(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1342](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1342) · [xxhash.h:1358](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1358)


<a id="method-capi_e9ee42fa35beceed"></a>
## `XXH3_64bits_internal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed64` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretLen` | `size_t` | Parameter of the source C declaration. |
| `f_hashLong` | `XXH3_hashLong64_f` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_64bits_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen , XXH3_hashLong64_f f_hashLong )
```

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_internal(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen; f_hashLong := input_f_hashLong)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6444](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6444)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e1a146a1d437ea73"></a>
## `XXH3_64bits_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | The state struct to reset. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_reset(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1250](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1250) · [xxhash.h:1269](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1269)


<a id="method-capi_9d193616e3617606"></a>
## `XXH3_64bits_reset_withSecret`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | The state struct to reset. |
| `secret` | `XXH_NOESCAPE const void *` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecret(statePtr := input_statePtr; secret := input_secret; secretSize := input_secretSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1293](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1293) · [xxhash.h:1317](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1317)


<a id="method-capi_9ee0059ba486dbb0"></a>
## `XXH3_64bits_reset_withSecretandSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | A pointer to an `XXH3_state_t` allocated with `XXH3_createState`(). |
| `secret` | `XXH_NOESCAPE const void *` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |
| `seed64` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_64bits_reset_withSecretandSeed ( XXH_NOESCAPE XXH3_state_t * statePtr , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed64 )
```

Resets an `XXH3_state_t` with secret data to begin a new hash.

**Result:** `XXH_OK` on success.
`XXH_ERROR` on failure.

see: XXH3_64bits_withSecretandSeed(). Contract is identical.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSecretandSeed(statePtr := input_statePtr; secret := input_secret; secretSize := input_secretSize; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:2001](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2001) · [xxhash.h:2015](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2015)


<a id="method-capi_7275c9571c507885"></a>
## `XXH3_64bits_reset_withSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_reset_withSeed(statePtr := input_statePtr; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1271](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1271) · [xxhash.h:1291](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1291)


<a id="method-capi_9e4f9a416fc81057"></a>
## `XXH3_64bits_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH3_state_t *` | The state struct to update. |
| `input` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_update(statePtr := input_statePtr; input := input_input; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1319](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1319) · [xxhash.h:1340](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1340)


<a id="method-capi_31b006cbd328e87a"></a>
## `XXH3_64bits_withSecret`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `len` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `secret` | `XXH_NOESCAPE const void *` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecret(data := input_data; len := input_len; secret := input_secret; secretSize := input_secretSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1186](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1186) · [xxhash.h:1218](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1218)


<a id="method-capi_310372fd73f87f1f"></a>
## `XXH3_64bits_withSecretandSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `data` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `len` bytes in size. |
| `len` | `size_t` | The length of `data`, in bytes. |
| `secret` | `XXH_NOESCAPE const void *` | The secret data. |
| `secretSize` | `size_t` | The length of `secret`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably.  These variants generate hash values using either: - `seed` for "short" keys (< `XXH3_MIDSIZE_MAX` = 240 bytes) - `secret` for "large" keys (>= `XXH3_MIDSIZE_MAX`).  This generally benefits speed, compared to `_withSeed()` or `_withSecret()`. `_withSeed()` has to generate the secret on the fly for "large" keys. It's fast, but can be perceptible for "not so large" keys (< 1 KB). `_withSecret()` has to generate the masks on the fly for "small" keys, which requires more instructions than _withSeed() variants. Therefore, _withSecretandSeed variant combines the best of both worlds.  When `secret` has been generated by XXH3_generateSecret_fromSeed(), this variant produces *exactly* the same results as `_withSeed()` variant, hence offering only a pure speed benefit on "large" input, by skipping the need to regenerate the secret for every large input.  Another usage scenario is to hash the secret to a 64-bit hash value, for example with XXH3_64bits(), which then becomes the seed, and then employ both the seed and the secret in _withSecretandSeed(). On top of speed, an added benefit is that each bit in the secret has a 50% chance to swap each bit in the output, via its impact to the seed.  This is not guaranteed when using the secret directly in "small data" scenarios, because only portions of the secret are employed for small data. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH3_64bits_withSecretandSeed ( XXH_NOESCAPE const void * data , size_t len , XXH_NOESCAPE const void * secret , size_t secretSize , XXH64_hash_t seed )
```

Calculates 64/128-bit seeded variant of XXH3 hash of `data.`

**Native result:** `XXH_PUREF XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_withSecretandSeed(data := input_data; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1942](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1942) · [xxhash.h:1977](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1977)


<a id="method-capi_01157d8d3937b2a3"></a>
## `XXH3_64bits_withSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_64bits_withSeed(input := input_input; length := input_length; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1151](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1151) · [xxhash.h:1175](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1175)


<a id="method-capi_009908897a03fa16"></a>
## `XXH3_accumulate_512_avx2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_accumulate_512_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx2(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5142](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5142)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff23e62f65cba257"></a>
## `XXH3_accumulate_512_avx512`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_accumulate_512_avx512 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_avx512(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5039](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5039)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_84074c1a3f10fcbd"></a>
## `XXH3_accumulate_512_lasx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lasx(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5822](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5822)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b3990102f9dfc80d"></a>
## `XXH3_accumulate_512_lsx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_lsx(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5758](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5758)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b90b02e689959003"></a>
## `XXH3_accumulate_512_neon`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_neon(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5366](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5366) · [xxhash.h:5391](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5391)


<a id="method-capi_16f86657219c14ca"></a>
## `XXH3_accumulate_512_rvv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_rvv(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5894)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_69c5d7cbfa131357"></a>
## `XXH3_accumulate_512_scalar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

Processes a 64 byte block of data using the scalar path.

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_scalar(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6068](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6068) · [xxhash.h:6073](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6073)


<a id="method-capi_ee446b46233021e8"></a>
## `XXH3_accumulate_512_sse2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_accumulate_512_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sse2(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5248)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_486603fd17bff0c3"></a>
## `XXH3_accumulate_512_sve`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_sve ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_sve(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5648](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5648)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3316b566f7ea1fc2"></a>
## `XXH3_accumulate_512_vsx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_accumulate_512_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT input , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_512_vsx(acc := input_acc; input := input_input; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5578](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5578)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fdb288837f209c2b"></a>
## `XXH3_accumulate_sve`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `xxh_u64 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `nbStripes` | `size_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_accumulate_sve ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , const xxh_u8 * XXH_RESTRICT secret , size_t nbStripes )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_accumulate_sve(acc := input_acc; input := input_input; secret := input_secret; nbStripes := input_nbStripes)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5688](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5688)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_27070425e19cfa8f"></a>
## `XXH3_combine16`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `h128` | `XXH128_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_combine16 ( void * dst , XXH128_hash_t h128 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_combine16(dst := input_dst; h128 := input_h128)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7451](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7451)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e7984b148d43d0c5"></a>
## `XXH3_consumeStripes`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `xxh_u64 * XXH_RESTRICT` | Pointer to the 8 accumulator lanes |
| `nbStripesSoFarPtr` | `size_t * XXH_RESTRICT` | In/out pointer to the number of leftover stripes in the block* |
| `nbStripesPerBlock` | `size_t` | Number of stripes in a block |
| `input` | `const xxh_u8 * XXH_RESTRICT` | Input pointer |
| `nbStripes` | `size_t` | Number of stripes to process |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Secret pointer |
| `secretLimit` | `size_t` | Offset of the last block in `secret` |
| `f_acc` | `XXH3_f_accumulate` | Pointer to an XXH3_accumulate implementation |
| `f_scramble` | `XXH3_f_scrambleAcc` | Pointer to an XXH3_scrambleAcc implementation |

```c
XXH_FORCE_INLINE const xxh_u8 * XXH3_consumeStripes ( xxh_u64 * XXH_RESTRICT acc , size_t * XXH_RESTRICT nbStripesSoFarPtr , size_t nbStripesPerBlock , const xxh_u8 * XXH_RESTRICT input , size_t nbStripes , const xxh_u8 * XXH_RESTRICT secret , size_t secretLimit , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

Processes a large input for XXH3_update() and XXH3_digest_long().

Unlike XXH3_hashLong_internal_loop(), this can process data that overlaps a block.

**Result:** Pointer past the end of `input` after processing

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_consumeStripes(acc := input_acc; nbStripesSoFarPtr := input_nbStripesSoFarPtr; nbStripesPerBlock := input_nbStripesPerBlock; input := input_input; nbStripes := input_nbStripes; secret := input_secret; secretLimit := input_secretLimit; f_acc := input_f_acc; f_scramble := input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6679](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6679) · [xxhash.h:6697](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6697)


<a id="method-capi_4653973ef0bd52e4"></a>
## `XXH3_copyState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst_state` | `XXH_NOESCAPE XXH3_state_t *` | The state to copy to. |
| `src_state` | `XXH_NOESCAPE const XXH3_state_t *` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH3_copyState ( XXH_NOESCAPE XXH3_state_t * dst_state , XXH_NOESCAPE const XXH3_state_t * src_state )
```

Copies one `XXH3_state_t` to another.

dst_state and `src_state` must not be `NULL` and must not overlap.

**Native result:** `void`.

pre:

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_copyState(dst_state := input_dst_state; src_state := input_src_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1240](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1240) · [xxhash.h:1248](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1248)


<a id="method-capi_1a9533d99101ec50"></a>
## `XXH3_createState`

### Arguments

No arguments.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH3_state_t * XXH3_createState ( void )
```

**Native result:** `XXH_MALLOCF XXH3_state_t *`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_createState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [xxhash.h:1237](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1237)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_3a591be4f0b84629"></a>
## `XXH3_digest_long`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `XXH64_hash_t *` | Parameter of the source C declaration. |
| `state` | `const XXH3_state_t *` | Parameter of the source C declaration. |
| `secret` | `const unsigned char *` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_digest_long ( XXH64_hash_t * acc , const XXH3_state_t * state , const unsigned char * secret )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_digest_long(acc := input_acc; state := input_state; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6840)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_06463f115aee73fc"></a>
## `XXH3_freeState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH3_state_t *` | Parameter of the source C declaration. |

```c
XXH_PUBLIC_API XXH_errorcode XXH3_freeState ( XXH3_state_t * statePtr )
```

**Native result:** `XXH_errorcode`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_freeState(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1238](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1238)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_8cc758caf46133f6"></a>
## `XXH3_generateSecret`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `secretBuffer` | `XXH_NOESCAPE void *` | A writable buffer for derived high-entropy secret data. |
| `secretSize` | `size_t` | Size of secretBuffer, in bytes.  Must be >= XXH3_SECRET_SIZE_MIN. |
| `customSeed` | `XXH_NOESCAPE const void *` | A user-defined content. |
| `customSeedSize` | `size_t` | Size of customSeed, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_generateSecret(secretBuffer := input_secretBuffer; secretSize := input_secretSize; customSeed := input_customSeed; customSeedSize := input_customSeedSize)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1837](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1837) · [xxhash.h:1895](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1895)


<a id="method-capi_5022c866a9fdd82d"></a>
## `XXH3_generateSecret_fromSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `secretBuffer` | `XXH_NOESCAPE void *` | A writable buffer of `XXH3_SECRET_DEFAULT_SIZE` bytes |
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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_generateSecret_fromSeed(secretBuffer := input_secretBuffer; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1897](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1897) · [xxhash.h:1935](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1935)


<a id="method-capi_02d8281e49532d2b"></a>
## `XXH3_hashLong_128b_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed64` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretLen` | `size_t` | Parameter of the source C declaration. |

```c
XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_hashLong_128b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

It's important for performance that XXH3_hashLong() is not inlined.

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_default(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7204](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7204) · [xxhash.h:7208](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7208)


<a id="method-capi_fcd11e7c70ed856a"></a>
## `XXH3_hashLong_128b_internal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretSize` | `size_t` | Parameter of the source C declaration. |
| `f_acc` | `XXH3_f_accumulate` | Parameter of the source C declaration. |
| `f_scramble` | `XXH3_f_scrambleAcc` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_internal ( const void * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_internal(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; f_acc := input_f_acc; f_scramble := input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7189](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7189)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7f263453e6c959d1"></a>
## `XXH3_hashLong_128b_withSecret`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed64` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretLen` | `size_t` | Parameter of the source C declaration. |

```c
XXH3_WITH_SECRET_INLINE XXH128_hash_t XXH3_hashLong_128b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

It's important for performance to pass `secretLen` (when it's static) to the compiler, so that it can properly optimize the vectorized loop.

When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE
breaks -Og, this is XXH_NO_INLINE.

**Native result:** `XXH3_WITH_SECRET_INLINE XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSecret(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7217](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7217) · [xxhash.h:7225](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7225)


<a id="method-capi_3fb5303517e81f0f"></a>
## `XXH3_hashLong_128b_withSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed64` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretLen` | `size_t` | Parameter of the source C declaration. |

```c
XXH_NO_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed ( const void * input , size_t len , XXH64_hash_t seed64 , const void * XXH_RESTRICT secret , size_t secretLen )
```

It's important for performance that XXH3_hashLong is not inlined.

**Native result:** `XXH_NO_INLINE XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7252](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7252) · [xxhash.h:7256](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7256)


<a id="method-capi_4ea75fb72662fd0d"></a>
## `XXH3_hashLong_128b_withSeed_internal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed64` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `f_acc` | `XXH3_f_accumulate` | Parameter of the source C declaration. |
| `f_scramble` | `XXH3_f_scrambleAcc` | Parameter of the source C declaration. |
| `f_initSec` | `XXH3_f_initCustomSecret` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH128_hash_t XXH3_hashLong_128b_withSeed_internal ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

**Native result:** `XXH_FORCE_INLINE XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_128b_withSeed_internal(input := input_input; len := input_len; seed64 := input_seed64; f_acc := input_f_acc; f_scramble := input_f_scramble; f_initSec := input_f_initSec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7235](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7235)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0846ae7fdf1b4dcf"></a>
## `XXH3_hashLong_64b_default`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed64` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretLen` | `size_t` | Parameter of the source C declaration. |

```c
XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_hashLong_64b_default ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

It's preferable for performance that XXH3_hashLong is not inlined, as it results in a smaller function for small data, easier to the instruction cache. Note that inside this no_inline function, we do inline the internal loop, and provide a statically defined secret size to allow optimization of vector loop.

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_default(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6382](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6382) · [xxhash.h:6389](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6389)


<a id="method-capi_19518f19c39acde7"></a>
## `XXH3_hashLong_64b_internal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretSize` | `size_t` | Parameter of the source C declaration. |
| `f_acc` | `XXH3_f_accumulate` | Parameter of the source C declaration. |
| `f_scramble` | `XXH3_f_scrambleAcc` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_internal ( const void * XXH_RESTRICT input , size_t len , const void * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_internal(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; f_acc := input_f_acc; f_scramble := input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6352](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6352)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_76e4fd68840a20c2"></a>
## `XXH3_hashLong_64b_withSecret`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed64` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretLen` | `size_t` | Parameter of the source C declaration. |

```c
XXH3_WITH_SECRET_INLINE XXH64_hash_t XXH3_hashLong_64b_withSecret ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed64 , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

It's important for performance to transmit secret's size (when it's static) so that the compiler can properly optimize the vectorized loop. This makes a big performance difference for "medium" keys (<1 KB) when using AVX instruction set. When the secret size is unknown, or on GCC 12 where the mix of NO_INLINE and FORCE_INLINE breaks -Og, this is XXH_NO_INLINE.

**Native result:** `XXH3_WITH_SECRET_INLINE XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSecret(input := input_input; len := input_len; seed64 := input_seed64; secret := input_secret; secretLen := input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6367](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6367) · [xxhash.h:6375](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6375)


<a id="method-capi_4dde472568b38433"></a>
## `XXH3_hashLong_64b_withSeed`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretLen` | `size_t` | Parameter of the source C declaration. |

```c
XXH_NO_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed ( const void * XXH_RESTRICT input , size_t len , XXH64_hash_t seed , const xxh_u8 * XXH_RESTRICT secret , size_t secretLen )
```

It's important for performance that XXH3_hashLong is not inlined.

**Native result:** `XXH_NO_INLINE XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed(input := input_input; len := input_len; seed := input_seed; secret := input_secret; secretLen := input_secretLen)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6427](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6427) · [xxhash.h:6431](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6431)


<a id="method-capi_7f1d4dd4cfe24ed5"></a>
## `XXH3_hashLong_64b_withSeed_internal`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |
| `f_acc` | `XXH3_f_accumulate` | Parameter of the source C declaration. |
| `f_scramble` | `XXH3_f_scrambleAcc` | Parameter of the source C declaration. |
| `f_initSec` | `XXH3_f_initCustomSecret` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH64_hash_t XXH3_hashLong_64b_withSeed_internal ( const void * input , size_t len , XXH64_hash_t seed , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble , XXH3_f_initCustomSecret f_initSec )
```

Generate a custom key based on alteration of default XXH3_kSecret with the seed, and then use this key for long mode hashing.

This operation is decently fast but nonetheless costs a little bit of time.
Try to avoid it whenever possible (typically when seed==0).

It's important for performance that XXH3_hashLong is not inlined. Not sure
why (uop cache maybe?), but the difference is large and easily measurable.

**Native result:** `XXH_FORCE_INLINE XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_64b_withSeed_internal(input := input_input; len := input_len; seed := input_seed; f_acc := input_f_acc; f_scramble := input_f_scramble; f_initSec := input_f_initSec)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6396](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6396) · [xxhash.h:6408](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6408)


<a id="method-capi_524586ba69016a24"></a>
## `XXH3_hashLong_internal_loop`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `xxh_u64 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretSize` | `size_t` | Parameter of the source C declaration. |
| `f_acc` | `XXH3_f_accumulate` | Parameter of the source C declaration. |
| `f_scramble` | `XXH3_f_scrambleAcc` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_hashLong_internal_loop ( xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_hashLong_internal_loop(acc := input_acc; input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; f_acc := input_f_acc; f_scramble := input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6272](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6272)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2c812dbc84f99651"></a>
## `XXH3_initCustomSecret_avx2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customSecret` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `seed64` | `xxh_u64` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_initCustomSecret_avx2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx2(customSecret := input_customSecret; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5205](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5205)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1033cd4bc5d1d922"></a>
## `XXH3_initCustomSecret_avx512`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customSecret` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `seed64` | `xxh_u64` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX512 void XXH3_initCustomSecret_avx512 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX512 void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_avx512(customSecret := input_customSecret; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5112](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5112)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_77b97ff98d564099"></a>
## `XXH3_initCustomSecret_rvv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customSecret` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `seed64` | `xxh_u64` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_initCustomSecret_rvv ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_rvv(customSecret := input_customSecret; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5969](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5969)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_44822593dd8f2a21"></a>
## `XXH3_initCustomSecret_scalar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customSecret` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `seed64` | `xxh_u64` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_initCustomSecret_scalar ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_scalar(customSecret := input_customSecret; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6131](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6131)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ff8234e5a59128ac"></a>
## `XXH3_initCustomSecret_sse2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `customSecret` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `seed64` | `xxh_u64` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_initCustomSecret_sse2 ( void * XXH_RESTRICT customSecret , xxh_u64 seed64 )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_initCustomSecret_sse2(customSecret := input_customSecret; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5312](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5312)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7dd0123d5a75a41e"></a>
## `XXH3_len_0to16_128b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_0to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

Assumption: `secret` size is >= XXH3_SECRET_SIZE_MIN

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_0to16_128b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7041](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7041) · [xxhash.h:7045](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7045)


<a id="method-capi_1bb641face33291c"></a>
## `XXH3_len_0to16_64b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_0to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_0to16_64b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4741](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4741)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_ee8fec7c4c35458e"></a>
## `XXH3_len_129to240_128b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretSize` | `size_t` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_NO_INLINE XXH_PUREF XXH128_hash_t XXH3_len_129to240_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_129to240_128b(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7120](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7120)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_83f58f6ceabf9915"></a>
## `XXH3_len_129to240_64b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretSize` | `size_t` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_NO_INLINE XXH_PUREF XXH64_hash_t XXH3_len_129to240_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_NO_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_129to240_64b(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4876](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4876)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_14073a38494508fb"></a>
## `XXH3_len_17to128_128b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretSize` | `size_t` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_17to128_128b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_17to128_128b(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:7076](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L7076)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_678646b6106d5e10"></a>
## `XXH3_len_17to128_64b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secretSize` | `size_t` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_17to128_64b ( const xxh_u8 * XXH_RESTRICT input , size_t len , const xxh_u8 * XXH_RESTRICT secret , size_t secretSize , XXH64_hash_t seed )
```

For mid range keys, XXH3 uses a Mum-hash variant.

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_17to128_64b(input := input_input; len := input_len; secret := input_secret; secretSize := input_secretSize; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4838](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4838) · [xxhash.h:4840](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4840)


<a id="method-capi_88193e53ee1f0912"></a>
## `XXH3_len_1to3_128b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_1to3_128b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6894](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6894) · [xxhash.h:6914](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6914)


<a id="method-capi_cde1f4dee991ba72"></a>
## `XXH3_len_1to3_64b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_1to3_64b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4669](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4669) · [xxhash.h:4686](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4686)


<a id="method-capi_437281d0da59dca0"></a>
## `XXH3_len_4to8_128b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_4to8_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_4to8_128b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6943](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6943)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_561892d5a185d67b"></a>
## `XXH3_len_4to8_64b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_4to8_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_4to8_64b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4708](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4708)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_70ecacebdba8189f"></a>
## `XXH3_len_9to16_128b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t XXH3_len_9to16_128b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH128_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_9to16_128b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6970](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6970)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5c48a76a328d1805"></a>
## `XXH3_len_9to16_64b`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 *` | Parameter of the source C declaration. |
| `seed` | `XXH64_hash_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t XXH3_len_9to16_64b ( const xxh_u8 * input , size_t len , const xxh_u8 * secret , XXH64_hash_t seed )
```

**Native result:** `XXH_FORCE_INLINE XXH_PUREF XXH64_hash_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_len_9to16_64b(input := input_input; len := input_len; secret := input_secret; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4724](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4724)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_0c5cf4aec90544bc"></a>
## `XXH3_mix16B`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `seed64` | `xxh_u64` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_mix16B(input := input_input; secret := input_secret; seed64 := input_seed64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4751](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4751) · [xxhash.h:4806](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4806)


<a id="method-capi_c77c83efa63e8677"></a>
## `XXH3_mix2Accs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `const xxh_u64 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u64 XXH3_mix2Accs ( const xxh_u64 * XXH_RESTRICT acc , const xxh_u8 * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_mix2Accs(acc := input_acc; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6305](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6305)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6448734258aaab42"></a>
## `XXH3_scalarRound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `void const * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `void const * XXH_RESTRICT` | Parameter of the source C declaration. |
| `lane` | `size_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_scalarRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT input , void const * XXH_RESTRICT secret , size_t lane )
```

Scalar round for `XXH3_accumulate_512_scalar`().

This is extracted to its own function because the NEON path uses a combination
of NEON and scalar.

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_scalarRound(acc := input_acc; input := input_input; secret := input_secret; lane := input_lane)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6042](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6042) · [xxhash.h:5359](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5359)


<a id="method-capi_98ac6c434c155476"></a>
## `XXH3_scalarScrambleRound`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `void const * XXH_RESTRICT` | Parameter of the source C declaration. |
| `lane` | `size_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_scalarScrambleRound ( void * XXH_RESTRICT acc , void const * XXH_RESTRICT secret , size_t lane )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_scalarScrambleRound(acc := input_acc; secret := input_secret; lane := input_lane)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:5363](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5363)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_de4f1a92b1b8b1e1"></a>
## `XXH3_scrambleAcc_avx2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void XXH3_scrambleAcc_avx2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_AVX2 XXH3_ACCUMULATE_TEMPLATE ( avx2 ) XXH_FORCE_INLINE XXH_TARGET_AVX2 void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [xxhash.h:5177](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5177)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b727f5634931d72b"></a>
## `XXH3_scrambleAcc_avx512`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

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

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [xxhash.h:5067](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5067) · [xxhash.h:5089](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5089)


<a id="method-capi_e30849b89f0144a5"></a>
## `XXH3_scrambleAcc_lasx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lasx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lasx ) XXH_FORCE_INLINE void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [xxhash.h:5856](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5856)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_1680c2be9980631b"></a>
## `XXH3_scrambleAcc_lsx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_lsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( lsx ) XXH_FORCE_INLINE void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [xxhash.h:5792](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5792)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_b880b90303149929"></a>
## `XXH3_scrambleAcc_neon`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void XXH3_scrambleAcc_neon ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( neon ) XXH_FORCE_INLINE void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [xxhash.h:5519](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5519)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_97f4f147cc069c63"></a>
## `XXH3_scrambleAcc_rvv`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void XXH3_scrambleAcc_rvv ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( rvv ) XXH_FORCE_INLINE void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [xxhash.h:5939](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5939)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_31f0167e709bb7ef"></a>
## `XXH3_scrambleAcc_scalar`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH3_scrambleAcc_scalar ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

Scrambles the accumulators after a large chunk has been read

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_scrambleAcc_scalar(acc := input_acc; secret := input_secret)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6117](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6117) · [xxhash.h:6122](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6122)


<a id="method-capi_d523b2b61a48315e"></a>
## `XXH3_scrambleAcc_sse2`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void XXH3_scrambleAcc_sse2 ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH_TARGET_SSE2 XXH3_ACCUMULATE_TEMPLATE ( sse2 ) XXH_FORCE_INLINE XXH_TARGET_SSE2 void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [xxhash.h:5284](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5284)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_6cebb4ceafdbe727"></a>
## `XXH3_scrambleAcc_vsx`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `void * XXH_RESTRICT` | Parameter of the source C declaration. |
| `secret` | `const void * XXH_RESTRICT` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void XXH3_scrambleAcc_vsx ( void * XXH_RESTRICT acc , const void * XXH_RESTRICT secret )
```

**Native result:** `XXH_FORCE_INLINE XXH3_ACCUMULATE_TEMPLATE ( vsx ) XXH_FORCE_INLINE void`.

**Call form:** the extracted source declaration is unresolved; result: compound C declarator needs source resolution

Source: [xxhash.h:5614](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L5614)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_7e40c7143c800e01"></a>
## `XXH3_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `XXH3_state_t * XXH_RESTRICT const` | Parameter of the source C declaration. |
| `input` | `const xxh_u8 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `f_acc` | `XXH3_f_accumulate` | Parameter of the source C declaration. |
| `f_scramble` | `XXH3_f_scrambleAcc` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_errorcode XXH3_update ( XXH3_state_t * XXH_RESTRICT const state , const xxh_u8 * XXH_RESTRICT input , size_t len , XXH3_f_accumulate f_acc , XXH3_f_scrambleAcc f_scramble )
```

This function accepts f_acc and f_scramble as function pointers, making it possible to implement multiple variants with different acc & scramble stages. This is notably useful to implement multiple vector variants with different intrinsics.

**Native result:** `XXH_FORCE_INLINE XXH_errorcode`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_update(state := input_state; input := input_input; len := input_len; f_acc := input_f_acc; f_scramble := input_f_scramble)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6737](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6737) · [xxhash.h:6742](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6742)


<a id="method-capi_91f925b5ad5e4c93"></a>
## `XXH3_update_regular`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `state` | `XXH_NOESCAPE XXH3_state_t *` | Parameter of the source C declaration. |
| `input` | `XXH_NOESCAPE const void *` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |

```c
XXH_NO_INLINE XXH_errorcode XXH3_update_regular ( XXH_NOESCAPE XXH3_state_t * state , XXH_NOESCAPE const void * input , size_t len )
```

Both XXH3_64bits_update and XXH3_128bits_update use this routine.

**Native result:** `XXH_NO_INLINE XXH_errorcode`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH3_update_regular(state := input_state; input := input_input; len := input_len)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6821](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6821) · [xxhash.h:6825](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6825)


<a id="method-capi_9414e22b0fb42608"></a>
## `XXH64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash's output predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH64(input := input_input; length := input_length; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L893) · [xxhash.h:909](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L909)


<a id="method-capi_500862020779b3c2"></a>
## `XXH64_canonicalFromHash`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `XXH_NOESCAPE XXH64_canonical_t *` | The `XXH64_canonical_t` pointer to be stored to. |
| `hash` | `XXH64_hash_t` | The `XXH64_hash_t` to be converted. |

```c
XXH_PUBLIC_API void XXH64_canonicalFromHash ( XXH_NOESCAPE XXH64_canonical_t * dst , XXH64_hash_t hash )
```

Converts an `XXH64_hash_t` to a big endian `XXH64_canonical_t`.

dst must not be `NULL`.

**Native result:** `void`.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_canonicalFromHash(dst := input_dst; hash := input_hash)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1022](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1022) · [xxhash.h:1033](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1033)


<a id="method-capi_6eb37a2d22285302"></a>
## `XXH64_consumeLong`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `xxh_u64 * XXH_RESTRICT` | Parameter of the source C declaration. |
| `input` | `xxh_u8 const * XXH_RESTRICT` | Parameter of the source C declaration. |
| `len` | `size_t` | Parameter of the source C declaration. |
| `align` | `XXH_alignment` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE const xxh_u8 * XXH64_consumeLong ( xxh_u64 * XXH_RESTRICT acc , xxh_u8 const * XXH_RESTRICT input , size_t len , XXH_alignment align )
```

Consumes a block of data for XXH64().

**Result:** the end input pointer.

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_consumeLong(acc := input_acc; input := input_input; len := input_len; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3557](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3557) · [xxhash.h:3564](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3564)


<a id="method-capi_f50f353f7d790d74"></a>
## `XXH64_copyState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst_state` | `XXH_NOESCAPE XXH64_state_t *` | The state to copy to. |
| `src_state` | `const XXH64_state_t *` | The state to copy from. |

```c
XXH_PUBLIC_API void XXH64_copyState ( XXH_NOESCAPE XXH64_state_t * dst_state , const XXH64_state_t * src_state )
```

Copies one `XXH64_state_t` to another.

dst_state and `src_state` must not be `NULL` and must not overlap.

**Native result:** `void`.

pre:

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_copyState(dst_state := input_dst_state; src_state := input_src_state)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:946](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L946) · [xxhash.h:954](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L954)


<a id="method-capi_ad37dd8a3a733aff"></a>
## `XXH64_createState`

### Arguments

No arguments.

```c
XXH_PUBLIC_API XXH_MALLOCF XXH64_state_t * XXH64_createState ( void )
```

Allocates an `XXH64_state_t`.

**Result:** An allocated pointer of `XXH64_state_t` on success.
`NULL` on failure.

note: Must be freed with XXH64_freeState().

see: `streaming_example` "Streaming Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_createState()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [xxhash.h:921](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L921) · [xxhash.h:931](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L931)


<a id="method-capi_0dc543cb77af2d6b"></a>
## `XXH64_digest`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE const XXH64_state_t *` | The state struct to calculate the hash from. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_digest(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:997](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L997) · [xxhash.h:1013](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1013)


<a id="method-capi_d215c06bd00a4190"></a>
## `XXH64_endian_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `input` | `const xxh_u8 *` | , len , seed Directly passed from `XXH64`(). |
| `len` | `size_t` | Parameter of the source C declaration. |
| `seed` | `xxh_u64` | Parameter of the source C declaration. |
| `align` | `XXH_alignment` | Whether `input` is aligned. |

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_endian_align ( const xxh_u8 * input , size_t len , xxh_u64 seed , XXH_alignment align )
```

The implementation for `XXH64`().

**Result:** The calculated hash.

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_endian_align(input := input_input; len := input_len; seed := input_seed; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3673](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3673) · [xxhash.h:3682](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3682)


<a id="method-capi_6466829dba2afc95"></a>
## `XXH64_finalize`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `hash` | `xxh_u64` | The hash to finalize. |
| `ptr` | `const xxh_u8 *` | The pointer to the remaining input. |
| `len` | `size_t` | The remaining length, modulo 32. |
| `align` | `XXH_alignment` | Whether `ptr` is aligned. |

```c
XXH_STATIC XXH_PUREF xxh_u64 XXH64_finalize ( xxh_u64 hash , const xxh_u8 * ptr , size_t len , XXH_alignment align )
```

Processes the last 0-31 bytes of `ptr.`

There may be up to 31 bytes remaining to consume from the input.
This final stage will digest them to ensure that all input bytes are present
in the final mix.

**Result:** The finalized hash

see: XXH32_finalize().

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_finalize(hash := input_hash; ptr := input_ptr; len := input_len; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3622](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3622) · [xxhash.h:3638](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3638)


<a id="method-capi_c6cd13b317a9dea6"></a>
## `XXH64_freeState`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH64_state_t *` | A pointer to an `XXH64_state_t` allocated with `XXH64_createState`(). |

```c
XXH_PUBLIC_API XXH_errorcode XXH64_freeState ( XXH64_state_t * statePtr )
```

Frees an `XXH64_state_t`.

**Result:** `XXH_OK`.

note: `statePtr` must be allocated with XXH64_createState().

see: `streaming_example` "Streaming Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_freeState(statePtr := input_statePtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:933](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L933) · [xxhash.h:944](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L944)


<a id="method-capi_bb994af40cae9290"></a>
## `XXH64_hashFromCanonical`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `src` | `XXH_NOESCAPE const XXH64_canonical_t *` | The `XXH64_canonical_t` to convert. |

```c
XXH_PUBLIC_API XXH_PUREF XXH64_hash_t XXH64_hashFromCanonical ( XXH_NOESCAPE const XXH64_canonical_t * src )
```

Converts an `XXH64_canonical_t` to a native `XXH64_hash_t`.

src must not be `NULL`.

**Result:** The converted hash.

pre:
see: `canonical_representation_example` "Canonical Representation Example"

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_hashFromCanonical(src := input_src)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:1035](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1035) · [xxhash.h:1047](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L1047)


<a id="method-capi_7ed2d2c8ea97a947"></a>
## `XXH64_initAccs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `xxh_u64 *` | Parameter of the source C declaration. |
| `seed` | `xxh_u64` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH64_initAccs ( xxh_u64 * acc , xxh_u64 seed )
```

Sets up the initial accumulator state for XXH64().

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_initAccs(acc := input_acc; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3543](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3543) · [xxhash.h:3548](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3548)


<a id="method-capi_b2d79ba51ae27877"></a>
## `XXH64_mergeAccs`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `const xxh_u64 *` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_PUREF xxh_u64 XXH64_mergeAccs ( const xxh_u64 * acc )
```

Merges the accumulator lanes together for XXH64()

**Native result:** `XXH_FORCE_INLINE XXH_PUREF xxh_u64`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_mergeAccs(acc := input_acc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3595](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3595) · [xxhash.h:3600](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3600)


<a id="method-capi_e70bc7022925e138"></a>
## `XXH64_reset`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH64_state_t *` | The state struct to reset. |
| `seed` | `XXH64_hash_t` | The 64-bit seed to alter the hash result predictably. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_reset(statePtr := input_statePtr; seed := input_seed)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:956](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L956) · [xxhash.h:972](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L972)


<a id="method-capi_33d0039e2448633a"></a>
## `XXH64_update`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `statePtr` | `XXH_NOESCAPE XXH64_state_t *` | The state struct to update. |
| `input` | `XXH_NOESCAPE const void *` | The block of data to be hashed, at least `length` bytes in size. |
| `length` | `size_t` | The length of `input`, in bytes. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH64_update(statePtr := input_statePtr; input := input_input; length := input_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:974](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L974) · [xxhash.h:995](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L995)


<a id="method-capi_fc3a42549028395c"></a>
## `XXH_mult32to64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `x` | `xxh_u64` | , y Numbers to be multiplied |
| `y` | `xxh_u64` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH_mult32to64(x := input_x; y := input_y)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4433](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4433) · [xxhash.h:4450](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4450)


<a id="method-capi_afa73e02fa14ab14"></a>
## `XXH_mult32to64_add64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `lhs` | `xxh_u64` | Parameter of the source C declaration. |
| `rhs` | `xxh_u64` | Parameter of the source C declaration. |
| `acc` | `xxh_u64` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH_mult32to64_add64(lhs := input_lhs; rhs := input_rhs; acc := input_acc)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:6012](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6012) · [xxhash.h:6027](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L6027)


<a id="method-capi_07fa92b2f3cf2af4"></a>
## `XXH_readBE32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memPtr` | `const void *` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u32 XXH_readBE32 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_readBE32(memPtr := input_memPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:2871](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2871)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_2f5aee7c7a1cd1de"></a>
## `XXH_readBE64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memPtr` | `const void *` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u64 XXH_readBE64 ( const void * memPtr )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_readBE64(memPtr := input_memPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3436](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3436)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_5e1ac1ea1e2590ef"></a>
## `XXH_readLE32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memPtr` | `const void *` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32 ( const void * memPtr )
```

XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

This is ideal for older compilers which don't inline memcpy.

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_readLE32(memPtr := input_memPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:2855](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2855) · [xxhash.h:2862](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2862)


<a id="method-capi_804afe076de25b07"></a>
## `XXH_readLE32_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `const void *` | Parameter of the source C declaration. |
| `align` | `XXH_alignment` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u32 XXH_readLE32_align ( const void * ptr , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE xxh_u32`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_readLE32_align(ptr := input_ptr; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:2893](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L2893)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_fe72815877933aa8"></a>
## `XXH_readLE64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `memPtr` | `const void *` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64 ( const void * memPtr )
```

XXH_FORCE_MEMORY_ACCESS==3 is an endian-independent byteshift load.

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_readLE64(memPtr := input_memPtr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3420](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3420) · [xxhash.h:3423](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3423)


<a id="method-capi_2f93d7b29162ead5"></a>
## `XXH_readLE64_align`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `const void *` | Parameter of the source C declaration. |
| `align` | `XXH_alignment` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u64 XXH_readLE64_align ( const void * ptr , XXH_alignment align )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_readLE64_align(ptr := input_ptr; align := input_align)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:3462](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L3462)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_15cbd2784a41bcd1"></a>
## `XXH_vec_loadu`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `const void *` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_loadu ( const void * ptr )
```

Performs an unaligned vector load and byte swaps it on big endian.

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_vec_loadu(ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4318](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4318) · [xxhash.h:4321](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4321)


<a id="method-capi_cc39d506f9a17030"></a>
## `XXH_vec_mule`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `xxh_u32x4` | Parameter of the source C declaration. |
| `b` | `xxh_u32x4` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mule ( xxh_u32x4 a , xxh_u32x4 b )
```

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_vec_mule(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4355](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4355)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_dd9e7909556c6d06"></a>
## `XXH_vec_mulo`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `a` | `xxh_u32x4` | Parameter of the source C declaration. |
| `b` | `xxh_u32x4` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_mulo ( xxh_u32x4 a , xxh_u32x4 b )
```

Adapted from https://github.com/google/highwayhash/blob/master/highwayhash/hh_vsx.h.

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_vec_mulo(a := input_a; b := input_b)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4348](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4348) · [xxhash.h:4349](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4349)


<a id="method-capi_707a0b2461c70f17"></a>
## `XXH_vec_revb`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `val` | `xxh_u64x2` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE xxh_u64x2 XXH_vec_revb ( xxh_u64x2 val )
```

A polyfill for POWER9's vec_revb().

**Native result:** `XXH_FORCE_INLINE xxh_u64x2`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_vec_revb(val := input_val)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4306](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4306) · [xxhash.h:4309](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4309)


<a id="method-capi_040781edb2982009"></a>
## `XXH_versionNumber`

### Arguments

No arguments.

```c
XXH_PUBLIC_API XXH_CONSTF unsigned XXH_versionNumber ( void )
```

Obtains the xxHash version.

This is mostly useful when xxHash is compiled as a shared library,
since the returned value comes from the library, as opposed to header file.

**Result:** `XXH_VERSION_NUMBER` of the invoked library.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_versionNumber()
```

This operation takes no arguments. Its native build profile and documented prerequisites still apply.

Source: [xxhash.h:555](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L555) · [xxhash.h:563](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L563)


<a id="method-capi_6dd2b3652beba0d0"></a>
## `XXH_vld1q_u64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `ptr` | `void const *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
hash\xxhash_modern\XXH_vld1q_u64(ptr := input_ptr)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4134](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4134) · [xxhash.h:4148](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4148)


<a id="method-capi_0c78c5dff01fe1c6"></a>
## `XXH_vmlal_high_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `uint64x2_t` | Parameter of the source C declaration. |
| `lhs` | `uint32x4_t` | Parameter of the source C declaration. |
| `rhs` | `uint32x4_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE uint64x2_t XXH_vmlal_high_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )
```

XXH_vmlal_low_u32 Assume the compiler converts this to vmlal_high_u32 on aarch64

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_vmlal_high_u32(acc := input_acc; lhs := input_lhs; rhs := input_rhs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4188](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4188) · [xxhash.h:4176](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4176)


<a id="method-capi_d326d9fed76989a1"></a>
## `XXH_vmlal_low_u32`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `acc` | `uint64x2_t` | Parameter of the source C declaration. |
| `lhs` | `uint32x4_t` | Parameter of the source C declaration. |
| `rhs` | `uint32x4_t` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE uint64x2_t XXH_vmlal_low_u32 ( uint64x2_t acc , uint32x4_t lhs , uint32x4_t rhs )
```

`vmlal_u32` on low and high halves of a vector.

This is a workaround for AArch64 GCC < 11 which implemented arm_neon.h with
inline assembly and were therefore incapable of merging the `vget_{low, high}_u32`
with `vmlal_u32`.

**Native result:** `XXH_FORCE_INLINE uint64x2_t`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_vmlal_low_u32(acc := input_acc; lhs := input_lhs; rhs := input_rhs)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4159](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4159) · [xxhash.h:4169](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4169)


<a id="method-capi_ae623d17919ef79c"></a>
## `XXH_writeLE64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dst` | `void *` | Parameter of the source C declaration. |
| `v64` | `xxh_u64` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE void XXH_writeLE64 ( void * dst , xxh_u64 v64 )
```

**Native result:** `XXH_FORCE_INLINE void`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_writeLE64(dst := input_dst; v64 := input_v64)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4987](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4987)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_158afc6641faedb2"></a>
## `XXH_xorshift64`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `v64` | `xxh_u64` | Parameter of the source C declaration. |
| `shift` | `int` | Parameter of the source C declaration. |

```c
XXH_FORCE_INLINE XXH_CONSTF xxh_u64 XXH_xorshift64 ( xxh_u64 v64 , int shift )
```

Seems to produce slightly better code on GCC for some reason.

**Native result:** `XXH_FORCE_INLINE XXH_CONSTF xxh_u64`.

**Call shape:**

```lm2
hash\xxhash_modern\XXH_xorshift64(v64 := input_v64; shift := input_shift)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [xxhash.h:4617](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4617) · [xxhash.h:4618](https://github.com/Cyan4973/xxHash/blob/c87183a77d67f7d37e3d2d1b7eaac5e7c695e4f0/xxhash.h#L4618)
