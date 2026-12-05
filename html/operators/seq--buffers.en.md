# Buffers and stream blocks

Buffers and stream blocks — the Apache APR-util and klib libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L2513) | Containers, hash tables, strings, sorting and numerical utilities. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/seq.lm2#L859) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-buffers"></a>
## Buffers and stream blocks

An APR brigade links a sequence of buckets. A bucket can represent memory, a file or a stream; splitting and copying change transfer structure, while flatten collects available bytes into one buffer.

### Sequences of blocks

| Arguments | Meaning and use |
| --- | --- |
| `b`, `bb`, `a`, `list` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | A brigade/bucket, split boundary or read range. Maxbytes bounds transferred bytes; block selects whether to wait for data. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Brigade input data, a buffer array or formatted text. Flush is called with ctx when accumulated buckets need to be emitted. |

- [`seq\brigade_cleanup`](../../docs/core_catalog/bindings/seq.lm2#L1461) — empty out an entire bucket brigade.
- [`seq\brigade_create`](../../docs/core_catalog/bindings/seq.lm2#L1539) — Create a new bucket brigade.
- [`seq\brigade_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1349) — destroy an entire bucket brigade.
- [`seq\brigade_flatten`](../../docs/core_catalog/bindings/seq.lm2#L1428) — Take a bucket brigade and store the data in a flat char*
- [`seq\brigade_insert_file`](../../docs/core_catalog/bindings/seq.lm2#L1271) — Utility function to insert a file (or a segment of a file) onto the end of the brigade.
- [`seq\brigade_length`](../../docs/core_catalog/bindings/seq.lm2#L910)
- [`seq\brigade_partition`](../../docs/core_catalog/bindings/seq.lm2#L1167) — Partition a bucket brigade at a given offset (in bytes from the start of the brigade).
- [`seq\brigade_pflatten`](../../docs/core_catalog/bindings/seq.lm2#L1441) — Creates a pool-allocated string representing a flat bucket brigade
- [`seq\brigade_printf`](../../docs/core_catalog/bindings/seq.lm2#L983) — Evaluate a printf and put the resulting string at the end of the bucket brigade.
- [`seq\brigade_putc`](../../docs/core_catalog/bindings/seq.lm2#L1025) — This function writes a character into a bucket brigade.
- [`seq\brigade_puts`](../../docs/core_catalog/bindings/seq.lm2#L1011) — This function writes a string into a bucket brigade.
- [`seq\brigade_putstrs`](../../docs/core_catalog/bindings/seq.lm2#L997) — This function writes an unspecified number of strings into a bucket brigade.
- [`seq\brigade_split`](../../docs/core_catalog/bindings/seq.lm2#L1370) — Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade.
- [`seq\brigade_split_ex`](../../docs/core_catalog/bindings/seq.lm2#L1382) — Move the buckets from the tail end of the existing brigade b into the brigade a.
- [`seq\brigade_split_line`](../../docs/core_catalog/bindings/seq.lm2#L1242) — Split a brigade to represent one LF line.
- [`seq\brigade_to_iovec`](../../docs/core_catalog/bindings/seq.lm2#L1416) — Create an iovec of the elements in a bucket_brigade... return number of elements used.
- [`seq\brigade_vprintf`](../../docs/core_catalog/bindings/seq.lm2#L939) — Evaluate a printf and put the resulting string at the end of the bucket brigade.
- [`seq\brigade_vputstrs`](../../docs/core_catalog/bindings/seq.lm2#L924) — This function writes a list of strings into a bucket brigade.
- [`seq\brigade_write`](../../docs/core_catalog/bindings/seq.lm2#L954) — This function writes a string into a bucket brigade.
- [`seq\brigade_writev`](../../docs/core_catalog/bindings/seq.lm2#L968) — This function writes multiple strings into a bucket brigade.

### Block types and operations

| Arguments | Meaning and use |
| --- | --- |
| `b`, `list`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | A bucket describes memory, a file, mmap, pipe or socket. Offset/length selects a range; allocator/pool determines bucket memory and lifetime. |

- [`seq\bucket_alloc`](../../docs/core_catalog/bindings/seq.lm2#L866) — Allocate memory for use by the buckets.
- [`seq\bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/seq.lm2#L1075) — Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.
- [`seq\bucket_alloc_create`](../../docs/core_catalog/bindings/seq.lm2#L1528) — Create a bucket allocator.
- [`seq\bucket_alloc_create_ex`](../../docs/core_catalog/bindings/seq.lm2#L1339) — Create a bucket allocator.
- [`seq\bucket_alloc_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1508) — Destroy a bucket allocator.
- [`seq\bucket_copy_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1498) — A place holder function that signifies that the copy function was not implemented for this bucket
- [`seq\bucket_destroy_noop`](../../docs/core_catalog/bindings/seq.lm2#L1466) — A place holder function that signifies that this bucket does not need to do anything special to be destroyed.
- [`seq\bucket_eos_create`](../../docs/core_catalog/bindings/seq.lm2#L1513) — Create an End of Stream bucket.
- [`seq\bucket_eos_make`](../../docs/core_catalog/bindings/seq.lm2#L1354) — Make the bucket passed in an EOS bucket.
- [`seq\bucket_file_create`](../../docs/core_catalog/bindings/seq.lm2#L1126)
- [`seq\bucket_file_enable_mmap`](../../docs/core_catalog/bindings/seq.lm2#L878) — Enable or disable memory-mapping for a FILE bucket (default is enabled)
- [`seq\bucket_file_make`](../../docs/core_catalog/bindings/seq.lm2#L1257)
- [`seq\bucket_flush_create`](../../docs/core_catalog/bindings/seq.lm2#L1518) — Create a flush bucket.
- [`seq\bucket_flush_make`](../../docs/core_catalog/bindings/seq.lm2#L1359) — Make the bucket passed in a FLUSH bucket.
- [`seq\bucket_free`](../../docs/core_catalog/bindings/seq.lm2#L1451) — Free memory previously allocated with apr_bucket_alloc().
- [`seq\bucket_immortal_create`](../../docs/core_catalog/bindings/seq.lm2#L1179) — Create a bucket referring to long-lived data.
- [`seq\bucket_immortal_make`](../../docs/core_catalog/bindings/seq.lm2#L1197) — Make the bucket passed in a bucket refer to long-lived data
- [`seq\bucket_mmap_create`](../../docs/core_catalog/bindings/seq.lm2#L1154) — Create a bucket referring to mmap()ed memory.
- [`seq\bucket_mmap_make`](../../docs/core_catalog/bindings/seq.lm2#L1229) — Make the bucket passed in a bucket refer to an MMAP'ed file
- [`seq\bucket_pipe_create`](../../docs/core_catalog/bindings/seq.lm2#L1637) — Create a bucket referring to a pipe.
- [`seq\bucket_pipe_make`](../../docs/core_catalog/bindings/seq.lm2#L1393) — Make the bucket passed in a bucket refer to a pipe
- [`seq\bucket_setaside_noop`](../../docs/core_catalog/bindings/seq.lm2#L1482) — This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function.
- [`seq\bucket_setaside_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1487) — A place holder function that signifies that the setaside function was not implemented for this bucket
- [`seq\bucket_shared_copy`](../../docs/core_catalog/bindings/seq.lm2#L1324) — Copy a refcounted bucket, incrementing the reference count.
- [`seq\bucket_shared_destroy`](../../docs/core_catalog/bindings/seq.lm2#L1471)
- [`seq\bucket_shared_make`](../../docs/core_catalog/bindings/seq.lm2#L1216)
- [`seq\bucket_shared_split`](../../docs/core_catalog/bindings/seq.lm2#L1037) — Split a bucket into two at the given point, and adjust the refcount to the underlying data.
- [`seq\bucket_simple_copy`](../../docs/core_catalog/bindings/seq.lm2#L1329) — Copy a simple bucket.
- [`seq\bucket_simple_split`](../../docs/core_catalog/bindings/seq.lm2#L1042) — Split a simple bucket into two at the given point.
- [`seq\bucket_socket_create`](../../docs/core_catalog/bindings/seq.lm2#L1648) — Create a bucket referring to a socket.
- [`seq\bucket_socket_make`](../../docs/core_catalog/bindings/seq.lm2#L1404) — Make the bucket passed in a bucket refer to a socket
- [`seq\bucket_split_notimpl`](../../docs/core_catalog/bindings/seq.lm2#L1064) — A place holder function that signifies that the split function was not implemented for this bucket
- [`seq\bucket_transient_create`](../../docs/core_catalog/bindings/seq.lm2#L1184) — Create a bucket referring to data on the stack.
- [`seq\bucket_transient_make`](../../docs/core_catalog/bindings/seq.lm2#L1202) — Make the bucket passed in a bucket refer to stack data

### Numeric helper

| Arguments | Meaning and use |
| --- | --- |
| `s`, `z` | For kf_gammap, s is the shape parameter and z the upper integration limit of the regularized lower incomplete gamma function P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/seq.lm2#L3954)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
