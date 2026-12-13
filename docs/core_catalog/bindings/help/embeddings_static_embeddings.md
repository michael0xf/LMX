# embeddings:static_embeddings — method reference

Pinned source version: `1.0.0-lmx`. License: MIT.

<a id="example"></a>
## LMX example · `lmx_static_embeddings_encode_ids`

Store vectors (1, 0) and (0, 1) in two table rows. Supply row indices 0 and 1, reserve two output numbers and disable length normalization.

```lm2
MeanVector:
    const: @ml\embedding\static_embeddings\lmx_embedding_table: table
    const: @uint32_t: ids
    @float: output
    return: ml\embedding\static_embeddings\lmx_embedding_status
    run:
        size_t: count := 2
        int: normalize := 0
        size_t: capacity := 2
        return: ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(table ids count normalize output capacity)
```

Status 0 means success. The output contains the component-wise mean, (0.5, 0.5).

[`lmx_static_embeddings_encode_ids`](#method-capi_1366d11eaa6d7b12)

## Practical examples

- [Mean pooling of token vectors](#scenario-more_science_mean_token_vector)

## Function examples

[`lmx_embedding_status_string`](#worked-capi_2d81a5a9e0f0d3cc)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_2d81a5a9e0f0d3cc"></a>
## `lmx_embedding_status_string`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `status` | `lmx_embedding_status` | Embedding operation status translated to a diagnostic string. † |

**LMX result type:** `const: @char`.

```c
const char * lmx_embedding_status_string ( lmx_embedding_status status )
```

**Native result:** `const char *`.

**Call shape [`lmx_embedding_status_string`](../ml.lm2#L238):**

```lm2
ml\embedding\static_embeddings\lmx_embedding_status_string(input_status)
```

<a id="worked-capi_2d81a5a9e0f0d3cc"></a>
**LMX example · `lmx_embedding_status_string`**

Save the address returned by `lmx_embedding_status_string` and check it before accessing the data.

```lm2
const: @char: address := ml\embedding\static_embeddings\lmx_embedding_status_string(status)
int: hasAddress := address != 0
```

Zero means there is no address. For a nonzero result the library determines how long it is valid.

**C implementation:** [lmx_static_embeddings.c:64](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=en#line-64)

Source: [lmx_static_embeddings.h:47](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=en#line-47) · [LMX adapter: ml.lm2:233](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-233)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding) · [Repository: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)


<a id="method-capi_1366d11eaa6d7b12"></a>
## `lmx_static_embeddings_encode_ids`

Arithmetic mean of the rows selected by ids, optionally L2-normalized.

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `table` | `const: @lmx_embedding_table` | Read-only row-major embedding values with vocabulary size, vector dimension, and available element count. † |
| `ids` | `const: @uint32_t` | Already tokenized row IDs whose embedding vectors are averaged; repeated IDs contribute repeatedly. † |
| `token_count` | `size_t` | Number of row IDs to average; zero produces a zero vector. † |
| `normalize` | `int` | Zero keeps the mean as-is; one applies L2 normalization, preserving a zero mean as zero. † |
| `output` | `@float` | Storage for the result produced by the operation. † |
| `output_count` | `size_t` | Number of entries in `output`. † |

**LMX result type:** `lmx_embedding_status`.

```c
lmx_embedding_status lmx_static_embeddings_encode_ids ( const lmx_embedding_table * table , const uint32_t * ids , size_t token_count , int normalize , float * output , size_t output_count )
```

**Native result:** `lmx_embedding_status`.

**Call shape [`lmx_static_embeddings_encode_ids`](../ml.lm2#L273):**

```lm2
ml\embedding\static_embeddings\lmx_static_embeddings_encode_ids(input_table input_ids input_token_count input_normalize input_output input_output_count)
```

<details>
<summary>Details from the library documentation</summary>

IDs are already tokenized and filtered by the caller. Repeated IDs count
repeatedly. No unknown/special/pad token is treated specially here.
normalize must be 0 or 1. An empty sequence returns a zero vector and OK;
ids may be NULL only when token_count is zero. A zero mean stays zero.
output_count must be at least table->dimensions; extra elements untouched.

The output must not overlap the table, table->values or ids. All buffers
must actually contain the declared number of elements. The table is read
only; no global state, allocation, file access or model download is used.
On a non-OK return, output contents are unspecified and must not be used.
A double accumulator is used for the mean. Results are C floats,
not a promise of bit-identical NumPy/Model2Vec inference.

</details>

**C implementation:** [lmx_static_embeddings.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Fsrc%2Flmx_static_embeddings.c&lang=en#line-7)

Source: [lmx_static_embeddings.h:27](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=en#line-27) · [LMX adapter: ml.lm2:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-255) · [lmx_static_embeddings.h:42](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fextensions%2Fembeddings%2Finclude%2Flmx_static_embeddings.h&lang=en#line-42) · [LMX adapter: ml.lm2:255](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fml.lm2&lang=en#line-255)

**Further reading:** [DevDocs: Mathematical functions (related C reference)](https://devdocs.io/c/numeric/math) · [Wikipedia: Word embedding](https://en.wikipedia.org/wiki/Word_embedding) · [Repository: static_embeddings](https://github.com/michael0xf/LMX/tree/39f65b1c0ce8ab1a2abaa27292e1d296ae6ecd4d/third_party/lmx_c99_compact/extensions/embeddings)

<a id="scenario-more_science_mean_token_vector"></a>
**Mean pooling of token vectors**

Two tokens have vectors [3,0] and [0,3]. Average their rows from the table, then normalize the result to unit length.

```lm3
include: "../bindings/standard.lm2"
include: "../bindings/math.lm2"
include: "../bindings/extensions/embeddings_static_embeddings.lm2"

MeanTokenVector:
    return: int
    run:
        [4]float: values := [3, 0, 0, 3]
        [2]uint32_t: ids := [0, 1]
        # Vocabulary table with two vectors, each containing two coordinates.
        StaticEmbeddingsNative\Table: table
        table\values := @values[0]
        table\value_count := 4
        table\vocabulary_size := 2
        table\dimensions := 2
        [2]float: out
        Standard\assert(ml\embedding\lmx_static_embeddings_encode_ids(@table @ids[0] 2 1 @out[0] 2) = StaticEmbeddingsNative\okay())
        Standard\assert(math\fabsf(out[0] - 0.7071067811865475) < 1e-6)
        Standard\assert(math\fabsf(out[1] - out[0]) < 1e-6)
        Standard\assert(math\fabsf(out[0] * out[0] + out[1] * out[1] - 1) < 1e-6)
        Standard\puts("normalized mean = [1/sqrt(2), 1/sqrt(2)]")
        return: 0
```

The mean [1.5,1.5] becomes [1/√2,1/√2]. Check both coordinates and the length; token IDs have already been prepared by the caller.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_mean_token_vector.lm3&lang=en&ref=main#line-1)
