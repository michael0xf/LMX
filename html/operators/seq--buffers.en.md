# Buffers and stream blocks

Buffers and stream blocks — the Apache APR-util and klib libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2522) | Containers, hash tables, strings, sorting and numerical utilities. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lm2) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L841) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-buffers"></a>
## Buffers and stream blocks

An APR brigade links a sequence of buckets. A bucket can represent memory, a file or a stream; splitting and copying change transfer structure, while flatten collects available bytes into one buffer.

### Sequences of blocks

| Arguments | Meaning and use |
| --- | --- |
| `b`, `bb`, `a`, `list` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | A brigade/bucket, split boundary or read range. Maxbytes bounds transferred bytes; block selects whether to wait for data. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Brigade input data, a buffer array or formatted text. Flush is called with ctx when accumulated buckets need to be emitted. |

- [`seq\brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1966)

  empty out an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list. This is similar to apr_brigade_destroy(), except that it does not deregister the brigade's pool cleanup function. Generally, you should use apr_brigade_destroy(). This function can be useful in situations where you have a single brigade that you wish to reuse many times by destroying all of the buckets in the brigade and putting new buckets into it later.

  **Call shape [`apr_brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1966):**

  ```lm2
  seq\apr_util\brigade_cleanup(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-37)

  Source: [apr_buckets.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L670) · [apr_buckets.h:681](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L681)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_189a4962e07b8dbe).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1772)

  Create a new bucket brigade. The bucket brigade is originally empty.

  **Result:** The empty bucket brigade

  **Call shape [`apr_brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1772):**

  ```lm2
  seq\apr_util\brigade_create(input_p input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-56)

  Source: [apr_buckets.h:653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L653) · [apr_buckets.h:660](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L660)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0617cc82c392d856).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2067)

  destroy an entire bucket brigade. This includes destroying all of the buckets within the bucket brigade's bucket list.

  **Call shape [`apr_brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2067):**

  ```lm2
  seq\apr_util\brigade_destroy(input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-50)

  Source: [apr_buckets.h:663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L663) · [apr_buckets.h:668](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L668)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_447e3fcca0986361).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1442)

  Take a bucket brigade and store the data in a flat char*

  **Call shape [`apr_brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1442):**

  ```lm2
  seq\apr_util\brigade_flatten(input_bb input_c input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-223)

  Source: [apr_buckets.h:744](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L744) · [apr_buckets.h:751](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L751)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_2e491dc485252c07).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1426)

  Utility function to insert a file (or a segment of a file) onto the end of the brigade. The file is split into multiple buckets if it is larger than the maximum size which can be represented by a single bucket.

  **Result:** the last bucket inserted

  **Call shape [`apr_brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1426):**

  ```lm2
  seq\apr_util\brigade_insert_file(input_bb input_f input_start input_len input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-717)

  Source: [apr_buckets.h:914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L914) · [apr_buckets.h:926](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L926)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1bc42ae65b22cf34).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1353)

  Return the total length of the brigade.

  **Call shape [`apr_brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L1353):**

  ```lm2
  seq\apr_util\brigade_length(input_bb input_read_all input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-190)

  Source: [apr_buckets.h:732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L732) · [apr_buckets.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L740)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_94d289b68256a79d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1337)

  Partition a bucket brigade at a given offset (in bytes from the start of the brigade). This is useful whenever a filter wants to use known ranges of bytes from the brigade; the ranges can even overlap. if APR_INCOMPLETE is returned, `after_point` will be set to the brigade sentinel.

  **Result:** APR_SUCCESS on success, APR_INCOMPLETE if the contents of the
  brigade were shorter than `point`, or an error code.

  **Call shape [`apr_brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1337):**

  ```lm2
  seq\apr_util\brigade_partition(input_b input_point input_after_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-104)

  Source: [apr_buckets.h:716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L716) · [apr_buckets.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L728)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eef131b778bbf9bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1459)

  Creates a pool-allocated string representing a flat bucket brigade

  **Call shape [`apr_brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1459):**

  ```lm2
  seq\apr_util\brigade_pflatten(input_bb input_c input_len input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-270)

  Source: [apr_buckets.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L755) · [apr_buckets.h:762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L762)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4017f4a198db6b8e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021)

  Evaluate a printf and put the resulting string at the end of the bucket brigade. ... The arguments to fill out the format

  **Result:** APR_SUCCESS or error code

  **Call form `apr_brigade_printf`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_brigade.c:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-639)

  Source: [apr_buckets.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L883) · [apr_buckets.h:893](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L893)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_14bed5b213762021).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1222)

  This function writes a character into a bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1222):**

  ```lm2
  seq\apr_util\brigade_putc(input_b input_flush input_ctx input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-432)

  Source: [apr_buckets.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L859) · [apr_buckets.h:867](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L867)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_16d79b2ed9bfbb43).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1240)

  This function writes a string into a bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1240):**

  ```lm2
  seq\apr_util\brigade_puts(input_bb input_flush input_ctx input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-619)

  Source: [apr_buckets.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L847) · [apr_buckets.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L855)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_29fbe6564f9a7346).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_putstrs`](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e)

  This function writes an unspecified number of strings into a bucket brigade. ... The strings to add

  **Result:** APR_SUCCESS or error code

  **Call form `apr_brigade_putstrs`:** variadic arguments require a finite typed specialization

  **C implementation:** [apr_brigade.c:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-626)

  Source: [apr_buckets.h:871](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L871) · [apr_buckets.h:879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L879)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_930c0b1f076e2e2e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1368)

  Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade. Buckets from e to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade.

  **Result:** The new brigade

  **Call shape [`apr_brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1368):**

  ```lm2
  seq\apr_util\brigade_split(input_b input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-98)

  Source: [apr_buckets.h:702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L702) · [apr_buckets.h:713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L713)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_34b96fa0f5966f6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1405)

  Move the buckets from the tail end of the existing brigade `b` into the brigade `a.` If `a` is NULL a new brigade is created. Buckets from `e` to the last bucket (inclusively) of brigade `b` are moved from `b` to the returned brigade `a.`

  **Result:** The brigade supplied in `a` or a new one if `a` was NULL.

  **Call shape [`apr_brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1405):**

  ```lm2
  seq\apr_util\brigade_split_ex(input_b input_e input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-71)

  Source: [apr_buckets.h:683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L683) · [apr_buckets.h:698](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_295c5b2a8dee77da).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1386)

  Split a brigade to represent one LF line.

  **Call shape [`apr_brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1386):**

  ```lm2
  seq\apr_util\brigade_split_line(input_bbOut input_bbIn input_block input_maxbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-306)

  Source: [apr_buckets.h:767](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L767) · [apr_buckets.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_af1b891db5d65d5e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1476)

  Create an iovec of the elements in a bucket_brigade... return number of elements used. This is useful for writing to a file or to the network efficiently.

  **Call shape [`apr_brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1476):**

  ```lm2
  seq\apr_util\brigade_to_iovec(input_b input_vec input_nvec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-364)

  Source: [apr_buckets.h:780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L780) · [apr_buckets.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L789)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_3a9458a92a269002).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1280)

  Evaluate a printf and put the resulting string at the end of the bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L1280):**

  ```lm2
  seq\apr_util\brigade_vprintf(input_b input_flush input_ctx input_fmt input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-687)

  Source: [apr_buckets.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L899) · [apr_buckets.h:909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L909)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5e6e791eab13941b).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1318)

  This function writes a list of strings into a bucket brigade.

  **Result:** APR_SUCCESS or error code.

  **Call shape [`apr_brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L1318):**

  ```lm2
  seq\apr_util\brigade_vputstrs(input_b input_flush input_ctx input_va)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-399)

  Source: [apr_buckets.h:792](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L792) · [apr_buckets.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c258f019b916cec6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1260)

  This function writes a string into a bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L1260):**

  ```lm2
  seq\apr_util\brigade_write(input_b input_flush input_ctx input_str input_nbyte)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-439)

  Source: [apr_buckets.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L805) · [apr_buckets.h:828](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L828)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5e51269f3b37d21a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1300)

  This function writes multiple strings into a bucket brigade.

  **Result:** APR_SUCCESS or error code

  **Call shape [`apr_brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L1300):**

  ```lm2
  seq\apr_util\brigade_writev(input_b input_flush input_ctx input_vec input_nvec)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_brigade.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_brigade.c&lang=en#line-498)

  Source: [apr_buckets.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L832) · [apr_buckets.h:841](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4eb1f1773734938e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Block types and operations

| Arguments | Meaning and use |
| --- | --- |
| `b`, `list`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | A bucket describes memory, a file, mmap, pipe or socket. Offset/length selects a range; allocator/pool determines bucket memory and lifetime. |

- [`seq\bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1072)

  Allocate memory for use by the buckets.

  **Call shape [`apr_bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L1072):**

  ```lm2
  seq\apr_util\bucket_alloc(input_size input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_alloc.c:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-156)

  Source: [apr_buckets.h:978](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L978) · [apr_buckets.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_eaa38629d5d1b489).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1151)

  Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.

  **Result:** The corresponding aligned/floored size.

  **Call shape [`apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1151):**

  ```lm2
  seq\apr_util\bucket_alloc_aligned_floor(input_list input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_alloc.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-125)

  Source: [apr_buckets.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L966) · [apr_buckets.h:974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L974)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_87c12bf88b69b8a5).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2082)

  Create a bucket allocator. The reason the allocator gets its memory from the pool's apr_allocator_t rather than from the pool itself is because the bucket allocator will free large memory blocks back to the allocator when it's done with them, thereby preventing memory footprint growth that would occur if we allocated from the pool.

  **Call shape [`apr_bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L2082):**

  ```lm2
  seq\apr_util\bucket_alloc_create(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_alloc.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-63)

  Source: [apr_buckets.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L935) · [apr_buckets.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_495c547084212257).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L2004)

  Create a bucket allocator.

  **Call shape [`apr_bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L2004):**

  ```lm2
  seq\apr_util\bucket_alloc_create_ex(input_allocator)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_alloc.c:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-92)

  Source: [apr_buckets.h:950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L950) · [apr_buckets.h:958](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L958)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_7fcd663738e803ff).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2055)

  Destroy a bucket allocator.

  **Call shape [`apr_bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L2055):**

  ```lm2
  seq\apr_util\bucket_alloc_destroy(input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_alloc.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-112)

  Source: [apr_buckets.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L960) · [apr_buckets.h:964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L964)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_cbe29002b4e8233a).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Memory management](https://en.wikipedia.org/wiki/Memory_management) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1701)

  A place holder function that signifies that the copy function was not implemented for this bucket

  **Result:** APR_ENOTIMPL

  **Call shape [`apr_bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1701):**

  ```lm2
  seq\apr_util\bucket_copy_notimpl(input_e input_c)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-37)

  Source: [apr_buckets.h:1152](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1152) · [apr_buckets.h:1159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1159)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_465f71e3af48ea5c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1991)

  A place holder function that signifies that this bucket does not need to do anything special to be destroyed. That's only the case for buckets that either have no data (metadata buckets) or buckets whose data pointer points to something that's not a bucket-type-specific structure, as with simple buckets where data points to a string and pipe buckets where data points directly to the apr_file_t.

  **Call shape [`apr_bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1991):**

  ```lm2
  seq\apr_util\bucket_destroy_noop(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-43)

  Source: [apr_buckets.h:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1162) · [apr_buckets.h:1171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1171)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c8accfc0286e9c2e).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L2038)

  Create an End of Stream bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L2038):**

  ```lm2
  seq\apr_util\bucket_eos_create(input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_eos.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=en#line-37)

  Source: [apr_buckets.h:1337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1337) · [apr_buckets.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1343)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b809c9baf30197b2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L2017)

  Make the bucket passed in an EOS bucket. This indicates that there is no more data coming from down the filter stack. All filters should flush at this point.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L2017):**

  ```lm2
  seq\apr_util\bucket_eos_make(input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_eos.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_eos.c&lang=en#line-27)

  Source: [apr_buckets.h:1345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1345) · [apr_buckets.h:1352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1352)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e6f00a40ef700cb3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1725)

  Create a bucket referring to a file. If the file is truncated such that the segment of the file referenced by the bucket no longer exists, an attempt to read from the bucket will fail with APR_EOF. apr_brigade_insert_file() should generally be used to insert files into brigades, since that function can correctly handle large file issues.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1725):**

  ```lm2
  seq\apr_util\bucket_file_create(input_fd input_offset input_len input_p input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_file.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-174)

  Source: [apr_buckets.h:1537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1537) · [apr_buckets.h:1553](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1553)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_0ef445fe02ca12a5).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1552)

  Enable or disable memory-mapping for a FILE bucket (default is enabled)

  **Result:** APR_SUCCESS normally, or an error code if the operation fails

  **Call shape [`apr_bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L1552):**

  ```lm2
  seq\apr_util\bucket_file_enable_mmap(input_b input_enabled)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_file.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-187)

  Source: [apr_buckets.h:1573](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1573) · [apr_buckets.h:1579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_958f6e27605bd115).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1607)

  Make the bucket passed in a bucket refer to a file

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1607):**

  ```lm2
  seq\apr_util\bucket_file_make(input_b input_fd input_offset input_len input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_file.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_file.c&lang=en#line-154)

  Source: [apr_buckets.h:1559](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1559) · [apr_buckets.h:1569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1569)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8857cc632d12dd5e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L2046)

  Create a flush bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L2046):**

  ```lm2
  seq\apr_util\bucket_flush_create(input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_flush.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=en#line-37)

  Source: [apr_buckets.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1354) · [apr_buckets.h:1361](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_16b38b973d744f16).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L2025)

  Make the bucket passed in a FLUSH bucket. This indicates that filters should flush their data. There is no guarantee that they will flush it, but this is the best we can do.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L2025):**

  ```lm2
  seq\apr_util\bucket_flush_make(input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_flush.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_flush.c&lang=en#line-27)

  Source: [apr_buckets.h:1363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1363) · [apr_buckets.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c852c4c74faf88dd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1953)

  Free memory previously allocated with apr_bucket_alloc().

  **Call shape [`apr_bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1953):**

  ```lm2
  seq\apr_util\bucket_free(input_block)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_alloc.c:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_alloc.c&lang=en#line-221)

  Source: [apr_buckets.h:985](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L985) · [apr_buckets.h:989](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L989)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_bd5c5da21d4da640).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1109)

  Create a bucket referring to long-lived data.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1109):**

  ```lm2
  seq\apr_util\bucket_immortal_create(input_buf input_nbyte input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_simple.c:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-68)

  Source: [apr_buckets.h:1372](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1372) · [apr_buckets.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1379)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d4bf645cd002b30f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1492)

  Make the bucket passed in a bucket refer to long-lived data

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1492):**

  ```lm2
  seq\apr_util\bucket_immortal_make(input_b input_buf input_nbyte)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_simple.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-56)

  Source: [apr_buckets.h:1383](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1383) · [apr_buckets.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1390)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_4559eed0add1a882).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1757)

  Create a bucket referring to mmap()ed memory.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1757):**

  ```lm2
  seq\apr_util\bucket_mmap_create(input_mm input_start input_length input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_mmap.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=en#line-90)

  Source: [apr_buckets.h:1474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1474) · [apr_buckets.h:1483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1483)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fa53ccef35c61dcb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1625)

  Make the bucket passed in a bucket refer to an MMAP'ed file

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1625):**

  ```lm2
  seq\apr_util\bucket_mmap_make(input_b input_mm input_start input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_mmap.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_mmap.c&lang=en#line-71)

  Source: [apr_buckets.h:1488](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1488) · [apr_buckets.h:1497](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1497)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_85dce27e290cab57).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1739)

  Create a bucket referring to a pipe.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1739):**

  ```lm2
  seq\apr_util\bucket_pipe_create(input_thispipe input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_pipe.c:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=en#line-101)

  Source: [apr_buckets.h:1519](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1519) · [apr_buckets.h:1525](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1525)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c6d57eff7fad9ada).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1586)

  Make the bucket passed in a bucket refer to a pipe

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1586):**

  ```lm2
  seq\apr_util\bucket_pipe_make(input_b input_thispipe)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_pipe.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_pipe.c&lang=en#line-78)

  Source: [apr_buckets.h:1528](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1528) · [apr_buckets.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1534)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_8f805a9c42a84db8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1641)

  This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function. This is appropriate for buckets that have "immortal" data -- the data will live at least as long as the bucket.

  **Result:** APR_SUCCESS

  **Call shape [`apr_bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1641):**

  ```lm2
  seq\apr_util\bucket_setaside_noop(input_data input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-19)

  Source: [apr_buckets.h:1120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1120) · [apr_buckets.h:1129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1129)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_b3ee05dd7b792069).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1649)

  A place holder function that signifies that the setaside function was not implemented for this bucket

  **Result:** APR_ENOTIMPL

  **Call shape [`apr_bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1649):**

  ```lm2
  seq\apr_util\bucket_setaside_notimpl(input_data input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-25)

  Source: [apr_buckets.h:1132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1132) · [apr_buckets.h:1139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1139)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_ce9b04c2a1a50a02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1678)

  Copy a refcounted bucket, incrementing the reference count. Most reference-counting bucket types will be able to use this function as their copy function without any additional type-specific handling.

  **Result:** APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Call shape [`apr_bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1678):**

  ```lm2
  seq\apr_util\bucket_shared_copy(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_refcount.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-33)

  Source: [apr_buckets.h:1312](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1312) · [apr_buckets.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1321)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_5faa19b502e2fb9e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1979)

  Decrement the refcount of the data in the bucket. This function should only be called by type-specific bucket destruction functions.

  **Result:** TRUE or FALSE; TRUE if the reference count is now
  zero, indicating that the shared resource itself can
  be destroyed by the caller.

  **Call shape [`apr_bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1979):**

  ```lm2
  seq\apr_util\bucket_shared_destroy(input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_refcount.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-44)

  Source: [apr_buckets.h:1288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1288) · [apr_buckets.h:1296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1296)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_a5966b2f9444a8d4).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: String (computer science)](https://en.wikipedia.org/wiki/String_%28computer_science%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1572)

  Initialize a bucket containing reference-counted data that may be shared. The caller must allocate the bucket if necessary and initialize its type-dependent fields, and allocate and initialize its own private data structure. This function should only be called by type-specific bucket creation functions.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1572):**

  ```lm2
  seq\apr_util\bucket_shared_make(input_b input_data input_start input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_refcount.c:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-51)

  Source: [apr_buckets.h:1270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1270) · [apr_buckets.h:1284](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1284)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_c55598af80105969).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1167)

  Split a bucket into two at the given point, and adjust the refcount to the underlying data. Most reference-counting bucket types will be able to use this function as their split function without any additional type-specific handling.

  **Result:** APR_EINVAL if the point is not within the bucket;
  APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Call shape [`apr_bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1167):**

  ```lm2
  seq\apr_util\bucket_shared_split(input_b input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_refcount.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_refcount.c&lang=en#line-19)

  Source: [apr_buckets.h:1298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1298) · [apr_buckets.h:1309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_e939898eca2903cd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1688)

  Copy a simple bucket. Most non-reference-counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their copy function without any additional type-specific handling.

  **Result:** APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Call shape [`apr_bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1688):**

  ```lm2
  seq\apr_util\bucket_simple_copy(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_simple.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-19)

  Source: [apr_buckets.h:1254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1254) · [apr_buckets.h:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1264)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_fa64cb98902e85f4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1177)

  Split a simple bucket into two at the given point. Most non-reference counting buckets that allow multiple references to the same block of data (eg transient and immortal) will use this as their split function without any additional type-specific handling.

  **Result:** APR_EINVAL if the point is not within the bucket;
  APR_ENOMEM if allocation failed;
  or APR_SUCCESS

  **Call shape [`apr_bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1177):**

  ```lm2
  seq\apr_util\bucket_simple_split(input_b input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_simple.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-28)

  Source: [apr_buckets.h:1240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1240) · [apr_buckets.h:1251](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1251)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_1f341daac9b324bb).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1896)

  Create a bucket referring to a socket.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1896):**

  ```lm2
  seq\apr_util\bucket_socket_create(input_thissock input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_socket.c:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=en#line-96)

  Source: [apr_buckets.h:1502](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1502) · [apr_buckets.h:1508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1508)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d1cf72281c1fbb59).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1663)

  Make the bucket passed in a bucket refer to a socket

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1663):**

  ```lm2
  seq\apr_util\bucket_socket_make(input_b input_thissock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_socket.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_socket.c&lang=en#line-78)

  Source: [apr_buckets.h:1510](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1510) · [apr_buckets.h:1516](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1516)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_d462d986c1b01e75).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Network socket](https://en.wikipedia.org/wiki/Network_socket) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1204)

  A place holder function that signifies that the split function was not implemented for this bucket

  **Result:** APR_ENOTIMPL

  **Call shape [`apr_bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1204):**

  ```lm2
  seq\apr_util\bucket_split_notimpl(input_data input_point)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets.c&lang=en#line-31)

  Source: [apr_buckets.h:1142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1142) · [apr_buckets.h:1149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1149)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_817c715a5d5d94b8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1118)

  Create a bucket referring to data on the stack.

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1118):**

  ```lm2
  seq\apr_util\bucket_transient_create(input_buf input_nbyte input_list)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_simple.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-109)

  Source: [apr_buckets.h:1394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1394) · [apr_buckets.h:1401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1401)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_335ccf2dc8107726).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

- [`seq\bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1501)

  Make the bucket passed in a bucket refer to stack data

  **Result:** The new bucket, or NULL if allocation failed

  **Call shape [`apr_bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1501):**

  ```lm2
  seq\apr_util\bucket_transient_make(input_b input_buf input_nbyte)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [apr_buckets_simple.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr-util%2Fbuckets%2Fapr_buckets_simple.c&lang=en#line-98)

  Source: [apr_buckets.h:1405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1405) · [apr_buckets.h:1412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr-util/include/apr_buckets.h#L1412)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr_util.md#method-capi_69ec586bff4816db).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr-util](https://svn.apache.org/repos/asf/apr/apr-util/)

### Numeric helper

| Arguments | Meaning and use |
| --- | --- |
| `s`, `z` | For kf_gammap, s is the shape parameter and z the upper integration limit of the regularized lower incomplete gamma function P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2720)

  **Call shape [`kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L2720):**

  ```lm2
  seq\klib\kf_gammap(input_s input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [kmath.c:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fklib%2Fkmath.c&lang=en#line-364)

  Source: [kmath.h:30](https://github.com/attractivechaos/klib/blob/97a0fcb790b43b9e5da8994f4671021fec036f19/kmath.h#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/base_klib.md#method-capi_488079c8de741d53).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Hash table](https://en.wikipedia.org/wiki/Hash_table) · [Wikipedia: Data structure](https://en.wikipedia.org/wiki/Data_structure) · [Repository: klib](https://github.com/attractivechaos/klib)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
