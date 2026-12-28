# Buffers and stream blocks

Buffers and stream blocks — the Apache APR-util and klib libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) · [Example](../../docs/core_catalog/bindings/help/base_klib.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2470) | Containers, hash tables, strings, sorting and numerical utilities. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#example) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L806) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-buffers"></a>
## Buffers and stream blocks

An APR brigade links a sequence of buckets. A bucket can represent memory, a file or a stream; splitting and copying change transfer structure, while flatten collects available bytes into one buffer.

### Sequences of blocks

| Arguments | Meaning and use |
| --- | --- |
| `b`, `bb`, `a`, `list` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | A brigade/bucket, split boundary or read range. Maxbytes bounds transferred bytes; block selects whether to wait for data. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Brigade input data, a buffer array or formatted text. Flush is called with ctx when accumulated buckets need to be emitted. |

- [`seq.brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1918)

  empty out an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list. This is similar to apr_brigade_destroy(), except that it does not deregister the brigade's pool cleanup function. Generally, you should use apr_brigade_destroy(). This function can be useful in situations where you have a single brigade that you wish to reuse many times by destroying all of the buckets in the brigade and putting new buckets into it later.

  **Call shape [`apr_brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1918):**

  ```lm2
  seq.apr_util\brigade_cleanup(input_data)
  ```

  **C implementation:** [apr_brigade.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-37)

  Source: [apr_buckets.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-670) · [LMX adapter: seq.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1909) · [apr_buckets.h:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-681) · [LMX adapter: seq.lm2:1909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_189a4962e07b8dbe).

  <a id="reading-method-capi_189a4962e07b8dbe"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1726)

  Create a new bucket brigade. The bucket brigade is originally empty.

  **Result:** The empty bucket brigade

  **Call shape [`apr_brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1726):**

  ```lm2
  seq.apr_util\brigade_create(input_p input_list)
  ```

  **C implementation:** [apr_brigade.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-56)

  Source: [apr_buckets.h:653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-653) · [LMX adapter: seq.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1716) · [apr_buckets.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-660) · [LMX adapter: seq.lm2:1716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1716)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0617cc82c392d856).

  <a id="reading-method-capi_0617cc82c392d856"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2019)

  destroy an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list.

  **Call shape [`apr_brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2019):**

  ```lm2
  seq.apr_util\brigade_destroy(input_b)
  ```

  **C implementation:** [apr_brigade.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-50)

  Source: [apr_buckets.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-663) · [LMX adapter: seq.lm2:2012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2012) · [apr_buckets.h:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-668) · [LMX adapter: seq.lm2:2012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2012)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_447e3fcca0986361).

  <a id="reading-method-capi_447e3fcca0986361"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`seq.brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1396)

  Take a bucket brigade and store the data in a flat char*

  **Call shape [`apr_brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1396):**

  ```lm2
  seq.apr_util\brigade_flatten(input_bb input_c input_len)
  ```

  **C implementation:** [apr_brigade.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-223)

  Source: [apr_buckets.h:744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-744) · [LMX adapter: seq.lm2:1385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1385) · [apr_buckets.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-751) · [LMX adapter: seq.lm2:1385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2e491dc485252c07).

  <a id="reading-method-capi_2e491dc485252c07"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1380)

  Utility function to insert a file (or a segment of a file) onto the end of the brigade. The file is split into multiple buckets if it is larger than the maximum size which can be represented by a single bucket.

  **Result:** the last bucket inserted

  **Call shape [`apr_brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1380):**

  ```lm2
  seq.apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
  ```

  **C implementation:** [apr_brigade.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-717)

  Source: [apr_buckets.h:914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-914) · [LMX adapter: seq.lm2:1365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1365) · [apr_buckets.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-926) · [LMX adapter: seq.lm2:1365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1365)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1bc42ae65b22cf34).

  <a id="reading-method-capi_1bc42ae65b22cf34"></a>

  [Explore: How files, directories and storage media preserve program data](../read.html?doc=html/reading/files-paths.en.md&lang=en)

- [`seq.brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1309)

  Return the total length of the brigade.

  **Call shape [`apr_brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1309):**

  ```lm2
  seq.apr_util\brigade_length(input_bb input_read_all input_length)
  ```

  <a id="worked-capi_94d289b68256a79d"></a>
  **LMX example · `apr_brigade_length`**

  Call `brigade_length` once and compare the status with the one expected for this case.

  ```lm2
  observed :seq.apr_util\apr_status_t seq.apr_util\brigade_length(bb read_all length)
  matched :int (observed = expectedStatus)
  ```

  Let `expectedStatus` hold the expected code of the same type. A match gives 1, including when testing an expected failure.

  **C implementation:** [apr_brigade.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-190)

  Source: [apr_buckets.h:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-732) · [LMX adapter: seq.lm2:1298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1298) · [apr_buckets.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-740) · [LMX adapter: seq.lm2:1298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1298)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_94d289b68256a79d).

  <a id="reading-method-capi_94d289b68256a79d"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1293)

  Partition a bucket brigade at a given offset (in bytes from the start of the brigade). This is useful whenever a filter wants to use known ranges of bytes from the brigade; the ranges can even overlap. if APR_INCOMPLETE is returned, `after_point` will be set to the brigade sentinel.

  **Result:** APR_SUCCESS on success, APR_INCOMPLETE if the contents of the
  brigade were shorter than `point`, or an error code.

  **Call shape [`apr_brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1293):**

  ```lm2
  seq.apr_util\brigade_partition(input_b input_point input_after_point)
  ```

  **C implementation:** [apr_brigade.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-104)

  Source: [apr_buckets.h:716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-716) · [LMX adapter: seq.lm2:1279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1279) · [apr_buckets.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-728) · [LMX adapter: seq.lm2:1279](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1279)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eef131b778bbf9bd).

  <a id="reading-method-capi_eef131b778bbf9bd"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1413)

  Creates a pool-allocated string representing a flat bucket brigade

  **Call shape [`apr_brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1413):**

  ```lm2
  seq.apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
  ```

  **C implementation:** [apr_brigade.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-270)

  Source: [apr_buckets.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-755) · [LMX adapter: seq.lm2:1401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1401) · [apr_buckets.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-762) · [LMX adapter: seq.lm2:1401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4017f4a198db6b8e).

  <a id="reading-method-capi_4017f4a198db6b8e"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021)

  Evaluate a printf and put the resulting string at the end of the bucket brigade. ... The arguments to fill out the format

  **Result:** APR_SUCCESS or error code

  **Call form `apr_brigade_printf`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_brigade.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-639)

  Source: [apr_buckets.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-883) · [LMX description: platform_extra_apr_util.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-161) · [apr_buckets.h:893](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-893) · [LMX description: platform_extra_apr_util.lmx:161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-161)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021).

  <a id="reading-method-capi_14bed5b213762021"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1178)

  This function writes a character into a bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1178):**

  ```lm2
  seq.apr_util\brigade_putc(input_b input_flush input_ctx input_c)
  ```

  **C implementation:** [apr_brigade.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-432)

  Source: [apr_buckets.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-859) · [LMX adapter: seq.lm2:1165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1165) · [apr_buckets.h:867](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-867) · [LMX adapter: seq.lm2:1165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1165)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_16d79b2ed9bfbb43).

  <a id="reading-method-capi_16d79b2ed9bfbb43"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1196)

  This function writes a string into a bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1196):**

  ```lm2
  seq.apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
  ```

  **C implementation:** [apr_brigade.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-619)

  Source: [apr_buckets.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-847) · [LMX adapter: seq.lm2:1183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1183) · [apr_buckets.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-855) · [LMX adapter: seq.lm2:1183](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1183)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_29fbe6564f9a7346).

  <a id="reading-method-capi_29fbe6564f9a7346"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_putstrs`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e)

  This function writes an unspecified number of strings into a bucket brigade. ... The strings to add

  **Result:** APR_SUCCESS or error code

  **Call form `apr_brigade_putstrs`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_brigade.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-626)

  Source: [apr_buckets.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-871) · [LMX description: platform_extra_apr_util.lmx:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-164) · [apr_buckets.h:879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-879) · [LMX description: platform_extra_apr_util.lmx:164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr_util.lmx&lang=en#line-164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e).

  <a id="reading-method-capi_930c0b1f076e2e2e"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`seq.brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1324)

  Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade. Buckets from e to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade.

  **Result:** The new brigade

  **Call shape [`apr_brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1324):**

  ```lm2
  seq.apr_util\brigade_split(input_b input_e)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Note that this function always allocates a new brigade
  so memory consumption should be carefully considered.

  </details>

  **C implementation:** [apr_brigade.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-98)

  Source: [apr_buckets.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-702) · [LMX adapter: seq.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1314) · [apr_buckets.h:713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-713) · [LMX adapter: seq.lm2:1314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1314)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34b96fa0f5966f6f).

  <a id="reading-method-capi_34b96fa0f5966f6f"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1360)

  Move the buckets from the tail end of the existing brigade `b` into the brigade `a.` If `a` is NULL a new brigade is created. Buckets from `e` to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade `a.`

  **Result:** The brigade supplied in `a` or a new one if `a` was NULL.

  **Call shape [`apr_brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1360):**

  ```lm2
  seq.apr_util\brigade_split_ex(input_b input_e input_a)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Note that this function allocates a new brigade if `a` is
  NULL so memory consumption should be carefully considered.

  </details>

  **C implementation:** [apr_brigade.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-71)

  Source: [apr_buckets.h:683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-683) · [LMX adapter: seq.lm2:1346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1346) · [apr_buckets.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-698) · [LMX adapter: seq.lm2:1346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_295c5b2a8dee77da).

  <a id="reading-method-capi_295c5b2a8dee77da"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1341)

  Split a brigade to represent one LF line.

  **Call shape [`apr_brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1341):**

  ```lm2
  seq.apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
  ```

  **C implementation:** [apr_brigade.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-306)

  Source: [apr_buckets.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-767) · [LMX adapter: seq.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1329) · [apr_buckets.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-775) · [LMX adapter: seq.lm2:1329](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1329)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_af1b891db5d65d5e).

  <a id="reading-method-capi_af1b891db5d65d5e"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1430)

  Create an iovec of the elements in a bucket_brigade... return number of elements used. This is useful for writing to a file or to the network efficiently.

  **Call shape [`apr_brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1430):**

  ```lm2
  seq.apr_util\brigade_to_iovec(input_b input_vec input_nvec)
  ```

  **C implementation:** [apr_brigade.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-364)

  Source: [apr_buckets.h:780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-780) · [LMX adapter: seq.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1418) · [apr_buckets.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-789) · [LMX adapter: seq.lm2:1418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1418)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3a9458a92a269002).

  <a id="reading-method-capi_3a9458a92a269002"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1236)

  Evaluate a printf and put the resulting string at the end of the bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1236):**

  ```lm2
  seq.apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
  ```

  **C implementation:** [apr_brigade.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-687)

  Source: [apr_buckets.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-899) · [LMX adapter: seq.lm2:1221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1221) · [apr_buckets.h:909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-909) · [LMX adapter: seq.lm2:1221](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1221)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5e6e791eab13941b).

  <a id="reading-method-capi_5e6e791eab13941b"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1274)

  This function writes a list of strings into a bucket brigade.

  **Result:** APR_SUCCESS or error code.

  **Call shape [`apr_brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1274):**

  ```lm2
  seq.apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
  ```

  **C implementation:** [apr_brigade.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-399)

  Source: [apr_buckets.h:792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-792) · [LMX adapter: seq.lm2:1261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1261) · [apr_buckets.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-800) · [LMX adapter: seq.lm2:1261](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1261)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c258f019b916cec6).

  <a id="reading-method-capi_c258f019b916cec6"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`seq.brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1216)

  This function writes a string into a bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1216):**

  ```lm2
  seq.apr_util\brigade_write(input_b input_flush input_ctx input_str input_nbyte)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The apr_brigade_write function attempts to be efficient with the
  handling of heap buckets. Regardless of the amount of data stored
  inside a heap bucket, heap buckets are a fixed size to promote their
  reuse.

  If an attempt is made to write a string to a brigade that already
  ends with a heap bucket, this function will attempt to pack the
  string into the remaining space in the previous heap bucket, before
  allocating a new heap bucket.

  This function always returns APR_SUCCESS, unless a flush function is
  passed, in which case the return value of the flush function will be
  returned if used.

  </details>

  **C implementation:** [apr_brigade.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-439)

  Source: [apr_buckets.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-805) · [LMX adapter: seq.lm2:1201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1201) · [apr_buckets.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-828) · [LMX adapter: seq.lm2:1201](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1201)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5e51269f3b37d21a).

  <a id="reading-method-capi_5e51269f3b37d21a"></a>

  [Explore: How files, directories and storage media preserve program data](../read.html?doc=html/reading/files-paths.en.md&lang=en)

- [`seq.brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1256)

  This function writes multiple strings into a bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1256):**

  ```lm2
  seq.apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
  ```

  **C implementation:** [apr_brigade.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-498)

  Source: [apr_buckets.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-832) · [LMX adapter: seq.lm2:1241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1241) · [apr_buckets.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-841) · [LMX adapter: seq.lm2:1241](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1241)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4eb1f1773734938e).

  <a id="reading-method-capi_4eb1f1773734938e"></a>

  [Explore: How files, directories and storage media preserve program data](../read.html?doc=html/reading/files-paths.en.md&lang=en)

### Block types and operations

| Arguments | Meaning and use |
| --- | --- |
| `b`, `list`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | A bucket describes memory, a file, mmap, pipe or socket. Offset/length selects a range; allocator/pool determines bucket memory and lifetime. |

- [`seq.bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1028)

  Allocate memory for use by the buckets.

  **Call shape [`apr_bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1028):**

  ```lm2
  seq.apr_util\bucket_alloc(input_size input_list)
  ```

  **C implementation:** [apr_buckets_alloc.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-156)

  Source: [apr_buckets.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-978) · [LMX adapter: seq.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1020) · [apr_buckets.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-983) · [LMX adapter: seq.lm2:1020](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1020)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eaa38629d5d1b489).

  <a id="reading-method-capi_eaa38629d5d1b489"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`seq.bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1107)

  Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.

  **Result:** The corresponding aligned/floored size.

  **Call shape [`apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1107):**

  ```lm2
  seq.apr_util\bucket_alloc_aligned_floor(input_list input_size)
  ```

  **C implementation:** [apr_buckets_alloc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-125)

  Source: [apr_buckets.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-966) · [LMX adapter: seq.lm2:1097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1097) · [apr_buckets.h:974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-974) · [LMX adapter: seq.lm2:1097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1097)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_87c12bf88b69b8a5).

  <a id="reading-method-capi_87c12bf88b69b8a5"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`seq.bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2034)

  Create a bucket allocator. The reason the allocator gets its memory from the pool's apr_allocator_t rather than from the pool itself is because the bucket allocator will free large memory blocks back to the allocator when it's done with them, thereby preventing memory footprint growth that would occur if we allocated from the pool.

  **Call shape [`apr_bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2034):**

  ```lm2
  seq.apr_util\bucket_alloc_create(input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The allocator must never be used by more than one thread at a time.

  </details>

  **C implementation:** [apr_buckets_alloc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-63)

  Source: [apr_buckets.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-935) · [LMX adapter: seq.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2024) · [apr_buckets.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-948) · [LMX adapter: seq.lm2:2024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2024)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_495c547084212257).

  <a id="reading-method-capi_495c547084212257"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`seq.bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1956)

  Create a bucket allocator.

  **Call shape [`apr_bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1956):**

  ```lm2
  seq.apr_util\bucket_alloc_create_ex(input_allocator)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: The allocator must never be used by more than one thread at a time.

  </details>

  **C implementation:** [apr_buckets_alloc.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-92)

  Source: [apr_buckets.h:950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-950) · [LMX adapter: seq.lm2:1948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1948) · [apr_buckets.h:958](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-958) · [LMX adapter: seq.lm2:1948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7fcd663738e803ff).

  <a id="reading-method-capi_7fcd663738e803ff"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`seq.bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2007)

  Destroy a bucket allocator.

  **Call shape [`apr_bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2007):**

  ```lm2
  seq.apr_util\bucket_alloc_destroy(input_list)
  ```

  **C implementation:** [apr_buckets_alloc.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-112)

  Source: [apr_buckets.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-960) · [LMX adapter: seq.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2002) · [apr_buckets.h:964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-964) · [LMX adapter: seq.lm2:2002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2002)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cbe29002b4e8233a).

  <a id="reading-method-capi_cbe29002b4e8233a"></a>

  [Explore: How a program allocates memory and releases it after use](../read.html?doc=html/reading/memory.en.md&lang=en)

- [`seq.bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1655)

  A place holder function that signifies that the copy function was not implemented for this bucket

  **Result:** APR_ENOTIMPL

  **Call shape [`apr_bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1655):**

  ```lm2
  seq.apr_util\bucket_copy_notimpl(input_e input_c)
  ```

  **C implementation:** [apr_buckets.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-37)

  Source: [apr_buckets.h:1152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1152) · [LMX adapter: seq.lm2:1646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1646) · [apr_buckets.h:1159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1159) · [LMX adapter: seq.lm2:1646](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1646)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_465f71e3af48ea5c).

  <a id="reading-method-capi_465f71e3af48ea5c"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1943)

  A place holder function that signifies that this bucket does not need to do anything special to be destroyed. That's only the case for buckets that either have no data (metadata buckets) or buckets whose data pointer points to something that's not a bucket-type-specific structure, as with simple buckets where data points to a string and pipe buckets where data points directly to the apr_file_t.

  **Call shape [`apr_bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1943):**

  ```lm2
  seq.apr_util\bucket_destroy_noop(input_data)
  ```

  **C implementation:** [apr_buckets.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-43)

  Source: [apr_buckets.h:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1162) · [LMX adapter: seq.lm2:1935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1935) · [apr_buckets.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1171) · [LMX adapter: seq.lm2:1935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1935)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c8accfc0286e9c2e).

  <a id="reading-method-capi_c8accfc0286e9c2e"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`seq.bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1990)

  Create an End of Stream bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1990):**

  ```lm2
  seq.apr_util\bucket_eos_create(input_list)
  ```

  **C implementation:** [apr_buckets_eos.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=en#line-37)

  Source: [apr_buckets.h:1337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1337) · [LMX adapter: seq.lm2:1982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1982) · [apr_buckets.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1343) · [LMX adapter: seq.lm2:1982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b809c9baf30197b2).

  <a id="reading-method-capi_b809c9baf30197b2"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1969)

  Make the bucket passed in an EOS bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1969):**

  ```lm2
  seq.apr_util\bucket_eos_make(input_b)
  ```

  <a id="worked-capi_e6f00a40ef700cb3"></a>
  **LMX example · `apr_bucket_eos_make`**

  Save the address returned by `bucket_eos_make` and check it before accessing the data.

  ```lm2
  address :@seq.apr_util\apr_bucket seq.apr_util\bucket_eos_make(b)
  hasAddress :int (address != 0)
  ```

  Zero means there is no address. For a nonzero result the library determines how long it is valid.

  **C implementation:** [apr_buckets_eos.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=en#line-27)

  Source: [apr_buckets.h:1345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1345) · [LMX adapter: seq.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1961) · [apr_buckets.h:1352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1352) · [LMX adapter: seq.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e6f00a40ef700cb3).

  <a id="reading-method-capi_e6f00a40ef700cb3"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1679)

  Create a bucket referring to a file. If the file is truncated such that the segment of the file referenced by the bucket no longer exists, an attempt to read from the bucket will fail with APR_EOF. apr_brigade_insert_file() should generally be used to insert files into brigades, since that function can correctly handle large file issues.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1679):**

  ```lm2
  seq.apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
  ```

  **C implementation:** [apr_buckets_file.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-174)

  Source: [apr_buckets.h:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1537) · [LMX adapter: seq.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1660) · [apr_buckets.h:1553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1553) · [LMX adapter: seq.lm2:1660](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1660)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0ef445fe02ca12a5).

  <a id="reading-method-capi_0ef445fe02ca12a5"></a>

  [Explore: How files, directories and storage media preserve program data](../read.html?doc=html/reading/files-paths.en.md&lang=en)

- [`seq.bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1506)

  Enable or disable memory-mapping for a FILE bucket (default is enabled)

  **Result:** APR_SUCCESS normally, or an error code if the operation fails

  **Call shape [`apr_bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1506):**

  ```lm2
  seq.apr_util\bucket_file_enable_mmap(input_b input_enabled)
  ```

  **C implementation:** [apr_buckets_file.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-187)

  Source: [apr_buckets.h:1573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1573) · [LMX adapter: seq.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1497) · [apr_buckets.h:1579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1579) · [LMX adapter: seq.lm2:1497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1497)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_958f6e27605bd115).

  <a id="reading-method-capi_958f6e27605bd115"></a>

  [Explore: How files, directories and storage media preserve program data](../read.html?doc=html/reading/files-paths.en.md&lang=en)

- [`seq.bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1561)

  Make the bucket passed in a bucket refer to a file

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1561):**

  ```lm2
  seq.apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
  ```

  **C implementation:** [apr_buckets_file.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-154)

  Source: [apr_buckets.h:1559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1559) · [LMX adapter: seq.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1545) · [apr_buckets.h:1569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1569) · [LMX adapter: seq.lm2:1545](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1545)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8857cc632d12dd5e).

  <a id="reading-method-capi_8857cc632d12dd5e"></a>

  [Explore: How files, directories and storage media preserve program data](../read.html?doc=html/reading/files-paths.en.md&lang=en)

- [`seq.bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L1998)

  Create a flush bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L1998):**

  ```lm2
  seq.apr_util\bucket_flush_create(input_list)
  ```

  **C implementation:** [apr_buckets_flush.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=en#line-37)

  Source: [apr_buckets.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1354) · [LMX adapter: seq.lm2:1982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1982) · [apr_buckets.h:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1361) · [LMX adapter: seq.lm2:1982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1982)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_16b38b973d744f16).

  <a id="reading-method-capi_16b38b973d744f16"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1977)

  Make the bucket passed in a FLUSH bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1977):**

  ```lm2
  seq.apr_util\bucket_flush_make(input_b)
  ```

  **C implementation:** [apr_buckets_flush.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=en#line-27)

  Source: [apr_buckets.h:1363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1363) · [LMX adapter: seq.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1961) · [apr_buckets.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1370) · [LMX adapter: seq.lm2:1961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1961)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c852c4c74faf88dd).

  <a id="reading-method-capi_c852c4c74faf88dd"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1905)

  Free memory previously allocated with apr_bucket_alloc().

  **Call shape [`apr_bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1905):**

  ```lm2
  seq.apr_util\bucket_free(input_block)
  ```

  **C implementation:** [apr_buckets_alloc.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-221)

  Source: [apr_buckets.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-985) · [LMX adapter: seq.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1900) · [apr_buckets.h:989](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-989) · [LMX adapter: seq.lm2:1900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1900)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bd5c5da21d4da640).

  <a id="reading-method-capi_bd5c5da21d4da640"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1065)

  Create a bucket referring to long-lived data.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1065):**

  ```lm2
  seq.apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
  ```

  **C implementation:** [apr_buckets_simple.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-68)

  Source: [apr_buckets.h:1372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1372) · [LMX adapter: seq.lm2:1054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1054) · [apr_buckets.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1379) · [LMX adapter: seq.lm2:1054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d4bf645cd002b30f).

  <a id="reading-method-capi_d4bf645cd002b30f"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1446)

  Make the bucket passed in a bucket refer to long-lived data

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1446):**

  ```lm2
  seq.apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
  ```

  **C implementation:** [apr_buckets_simple.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-56)

  Source: [apr_buckets.h:1383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1383) · [LMX adapter: seq.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1435) · [apr_buckets.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1390) · [LMX adapter: seq.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1435)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4559eed0add1a882).

  <a id="reading-method-capi_4559eed0add1a882"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1711)

  Create a bucket referring to mmap()ed memory.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1711):**

  ```lm2
  seq.apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
  ```

  **C implementation:** [apr_buckets_mmap.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=en#line-90)

  Source: [apr_buckets.h:1474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1474) · [LMX adapter: seq.lm2:1698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1698) · [apr_buckets.h:1483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1483) · [LMX adapter: seq.lm2:1698](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1698)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fa53ccef35c61dcb).

  <a id="reading-method-capi_fa53ccef35c61dcb"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1579)

  Make the bucket passed in a bucket refer to an MMAP'ed file

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1579):**

  ```lm2
  seq.apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
  ```

  **C implementation:** [apr_buckets_mmap.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=en#line-71)

  Source: [apr_buckets.h:1488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1488) · [LMX adapter: seq.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1566) · [apr_buckets.h:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1497) · [LMX adapter: seq.lm2:1566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1566)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_85dce27e290cab57).

  <a id="reading-method-capi_85dce27e290cab57"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1693)

  Create a bucket referring to a pipe.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1693):**

  ```lm2
  seq.apr_util\bucket_pipe_create(input_thispipe input_list)
  ```

  **C implementation:** [apr_buckets_pipe.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=en#line-101)

  Source: [apr_buckets.h:1519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1519) · [LMX adapter: seq.lm2:1684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1684) · [apr_buckets.h:1525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1525) · [LMX adapter: seq.lm2:1684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1684)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c6d57eff7fad9ada).

  <a id="reading-method-capi_c6d57eff7fad9ada"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1540)

  Make the bucket passed in a bucket refer to a pipe

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1540):**

  ```lm2
  seq.apr_util\bucket_pipe_make(input_b input_thispipe)
  ```

  **C implementation:** [apr_buckets_pipe.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=en#line-78)

  Source: [apr_buckets.h:1528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1528) · [LMX adapter: seq.lm2:1531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1531) · [apr_buckets.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1534) · [LMX adapter: seq.lm2:1531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1531)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8f805a9c42a84db8).

  <a id="reading-method-capi_8f805a9c42a84db8"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1595)

  This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function. This is appropriate for buckets that have "immortal" data -- the data will live at least as long as the bucket.

  **Result:** APR_SUCCESS

  **Call shape [`apr_bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1595):**

  ```lm2
  seq.apr_util\bucket_setaside_noop(input_data input_pool)
  ```

  **C implementation:** [apr_buckets.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-19)

  Source: [apr_buckets.h:1120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1120) · [LMX adapter: seq.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1584) · [apr_buckets.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1129) · [LMX adapter: seq.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1584)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b3ee05dd7b792069).

  <a id="reading-method-capi_b3ee05dd7b792069"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1603)

  A place holder function that signifies that the setaside function was not implemented for this bucket

  **Result:** APR_ENOTIMPL

  **Call shape [`apr_bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1603):**

  ```lm2
  seq.apr_util\bucket_setaside_notimpl(input_data input_pool)
  ```

  **C implementation:** [apr_buckets.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-25)

  Source: [apr_buckets.h:1132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1132) · [LMX adapter: seq.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1584) · [apr_buckets.h:1139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1139) · [LMX adapter: seq.lm2:1584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1584)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ce9b04c2a1a50a02).

  <a id="reading-method-capi_ce9b04c2a1a50a02"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1632)

  Copy a refcounted bucket, incrementing the reference count. Most reference-counting bucket types will be able to use this function as their copy function without any additional type-specific handling.

  **Result:** APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Call shape [`apr_bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1632):**

  ```lm2
  seq.apr_util\bucket_shared_copy(input_a input_b)
  ```

  **C implementation:** [apr_buckets_refcount.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-33)

  Source: [apr_buckets.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1312) · [LMX adapter: seq.lm2:1622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1622) · [apr_buckets.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1321) · [LMX adapter: seq.lm2:1622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5faa19b502e2fb9e).

  <a id="reading-method-capi_5faa19b502e2fb9e"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1931)

  Decrement the refcount of the data in the bucket. This function should only be called by type-specific bucket destruction functions.

  **Result:** TRUE or FALSE; TRUE if the reference count is now
  zero, indicating that the shared resource itself can
  be destroyed by the caller.

  **Call shape [`apr_bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1931):**

  ```lm2
  seq.apr_util\bucket_shared_destroy(input_data)
  ```

  **C implementation:** [apr_buckets_refcount.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-44)

  Source: [apr_buckets.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1288) · [LMX adapter: seq.lm2:1922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1922) · [apr_buckets.h:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1296) · [LMX adapter: seq.lm2:1922](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a5966b2f9444a8d4).

  <a id="reading-method-capi_a5966b2f9444a8d4"></a>

  [Explore: Why a character, a byte and a visible letter have different lengths](../read.html?doc=html/reading/unicode-text.en.md&lang=en)

- [`seq.bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1526)

  Initialize a bucket containing reference-counted data that may be shared. The caller must allocate the bucket if necessary and initialize its type-dependent fields, and allocate and initialize its own private data structure. This function should only be called by type-specific bucket creation functions.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1526):**

  ```lm2
  seq.apr_util\bucket_shared_make(input_b input_data input_start input_length)
  ```

  **C implementation:** [apr_buckets_refcount.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-51)

  Source: [apr_buckets.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1270) · [LMX adapter: seq.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1511) · [apr_buckets.h:1284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1284) · [LMX adapter: seq.lm2:1511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1511)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c55598af80105969).

  <a id="reading-method-capi_c55598af80105969"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1123)

  Split a bucket into two at the given point, and adjust the refcount to the underlying data. Most reference-counting bucket types will be able to use this function as their split function without any additional type-specific handling.

  **Result:** APR_EINVAL if the point is not within the bucket;
  APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Call shape [`apr_bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1123):**

  ```lm2
  seq.apr_util\bucket_shared_split(input_b input_point)
  ```

  **C implementation:** [apr_buckets_refcount.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-19)

  Source: [apr_buckets.h:1298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1298) · [LMX adapter: seq.lm2:1112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1112) · [apr_buckets.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1309) · [LMX adapter: seq.lm2:1112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1112)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e939898eca2903cd).

  <a id="reading-method-capi_e939898eca2903cd"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1642)

  Copy a simple bucket. Most non-reference-counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their copy function without any additional type-specific handling.

  **Result:** APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Call shape [`apr_bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1642):**

  ```lm2
  seq.apr_util\bucket_simple_copy(input_a input_b)
  ```

  **C implementation:** [apr_buckets_simple.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-19)

  Source: [apr_buckets.h:1254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1254) · [LMX adapter: seq.lm2:1622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1622) · [apr_buckets.h:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1264) · [LMX adapter: seq.lm2:1622](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1622)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fa64cb98902e85f4).

  <a id="reading-method-capi_fa64cb98902e85f4"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1133)

  Split a simple bucket into two at the given point. Most non-reference counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their split function without any additional type-specific handling.

  **Result:** APR_EINVAL if the point is not within the bucket;
  APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Call shape [`apr_bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1133):**

  ```lm2
  seq.apr_util\bucket_simple_split(input_b input_point)
  ```

  **C implementation:** [apr_buckets_simple.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-28)

  Source: [apr_buckets.h:1240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1240) · [LMX adapter: seq.lm2:1112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1112) · [apr_buckets.h:1251](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1251) · [LMX adapter: seq.lm2:1112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1112)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1f341daac9b324bb).

  <a id="reading-method-capi_1f341daac9b324bb"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1850)

  Create a bucket referring to a socket.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1850):**

  ```lm2
  seq.apr_util\bucket_socket_create(input_thissock input_list)
  ```

  **C implementation:** [apr_buckets_socket.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=en#line-96)

  Source: [apr_buckets.h:1502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1502) · [LMX adapter: seq.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1841) · [apr_buckets.h:1508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1508) · [LMX adapter: seq.lm2:1841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d1cf72281c1fbb59).

  <a id="reading-method-capi_d1cf72281c1fbb59"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`seq.bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1617)

  Make the bucket passed in a bucket refer to a socket

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1617):**

  ```lm2
  seq.apr_util\bucket_socket_make(input_b input_thissock)
  ```

  **C implementation:** [apr_buckets_socket.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=en#line-78)

  Source: [apr_buckets.h:1510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1510) · [LMX adapter: seq.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1608) · [apr_buckets.h:1516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1516) · [LMX adapter: seq.lm2:1608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1608)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d462d986c1b01e75).

  <a id="reading-method-capi_d462d986c1b01e75"></a>

  [Explore: How sockets and packets carry bytes between programs](../read.html?doc=html/reading/sockets.en.md&lang=en)

- [`seq.bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1160)

  A place holder function that signifies that the split function was not implemented for this bucket

  **Result:** APR_ENOTIMPL

  **Call shape [`apr_bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1160):**

  ```lm2
  seq.apr_util\bucket_split_notimpl(input_data input_point)
  ```

  **C implementation:** [apr_buckets.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-31)

  Source: [apr_buckets.h:1142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1142) · [LMX adapter: seq.lm2:1151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1151) · [apr_buckets.h:1149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1149) · [LMX adapter: seq.lm2:1151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1151)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_817c715a5d5d94b8).

  <a id="reading-method-capi_817c715a5d5d94b8"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1074)

  Create a bucket referring to data on the stack.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1074):**

  ```lm2
  seq.apr_util\bucket_transient_create(input_buf input_nbyte input_list)
  ```

  **C implementation:** [apr_buckets_simple.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-109)

  Source: [apr_buckets.h:1394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1394) · [LMX adapter: seq.lm2:1054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1054) · [apr_buckets.h:1401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1401) · [LMX adapter: seq.lm2:1054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1054)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_335ccf2dc8107726).

  <a id="reading-method-capi_335ccf2dc8107726"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

- [`seq.bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1455)

  Make the bucket passed in a bucket refer to stack data

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1455):**

  ```lm2
  seq.apr_util\bucket_transient_make(input_b input_buf input_nbyte)
  ```

  **C implementation:** [apr_buckets_simple.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-98)

  Source: [apr_buckets.h:1405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1405) · [LMX adapter: seq.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1435) · [apr_buckets.h:1412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Finclude%2Fapr_buckets.h&lang=en#line-1412) · [LMX adapter: seq.lm2:1435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-1435)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_69ec586bff4816db).

  <a id="reading-method-capi_69ec586bff4816db"></a>

  [Explore: What the standard library provides and how programs stay portable](../read.html?doc=html/reading/portable-c.en.md&lang=en)

### Numeric helper

| Arguments | Meaning and use |
| --- | --- |
| `s`, `z` | For kf_gammap, s is the shape parameter and z the upper integration limit of the regularized lower incomplete gamma function P(s, z). |

- [`seq.kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2585)

  **Call shape [`kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2585):**

  ```lm2
  seq.klib\kf_gammap(input_s input_z)
  ```

  <a id="worked-capi_488079c8de741d53"></a>
  **LMX example · `kf_gammap`**

  Measure how far the result of `kf_gammap` lies from `reference`.

  ```lm2
  double:
      observed := seq.klib\kf_gammap(s z), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **C implementation:** [kmath.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-364)

  Source: [kmath.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.h&lang=en#line-30) · [LMX adapter: seq.lm2:2579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fseq.lm2&lang=en#line-2579)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_488079c8de741d53).

  <a id="reading-method-capi_488079c8de741d53"></a>

  [Explore: How keys, hash tables and hashes help find values](../read.html?doc=html/reading/maps-hashes.en.md&lang=en)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
