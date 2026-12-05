# Buffers and stream blocks

Buffers and stream blocks — the Apache APR-util and klib libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_klib.lm3) | Containers, hash tables, strings, sorting and numerical utilities. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-buffers"></a>
## Buffers and stream blocks

An APR brigade links a sequence of buckets. A bucket can represent memory, a file or a stream; splitting and copying change transfer structure, while flatten collects available bytes into one buffer.

### Sequences of blocks

| Arguments | Meaning and use |
| --- | --- |
| `b`, `bb`, `a`, `list` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `b`, `bb`, `len`, `e`, `bbIn`, `bbOut`, `point`, `after_point` | A brigade/bucket, split boundary or read range. Maxbytes bounds transferred bytes; block selects whether to wait for data. |
| `flush`, `ctx`, `str`, `vec`, `nvec`, `fmt`, `varargs`, `va` | Brigade input data, a buffer array or formatted text. Flush is called with ctx when accumulated buckets need to be emitted. |

- [`seq\apr_brigade_cleanup`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2939) — empty out an entire bucket brigade.
- [`seq\apr_brigade_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2951) — Create a new bucket brigade.
- [`seq\apr_brigade_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2964) — destroy an entire bucket brigade.
- [`seq\apr_brigade_flatten`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2976) — Take a bucket brigade and store the data in a flat char*
- [`seq\apr_brigade_insert_file`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L2990) — Utility function to insert a file (or a segment of a file) onto the end of the brigade.
- [`seq\apr_brigade_length`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3006)
- [`seq\apr_brigade_partition`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3020) — Partition a bucket brigade at a given offset (in bytes from the start of the brigade).
- [`seq\apr_brigade_pflatten`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3034) — Creates a pool-allocated string representing a flat bucket brigade
- [`seq\apr_brigade_printf`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3049) — Evaluate a printf and put the resulting string at the end of the bucket brigade.
- [`seq\apr_brigade_putc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3065) — This function writes a character into a bucket brigade.
- [`seq\apr_brigade_puts`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3080) — This function writes a string into a bucket brigade.
- [`seq\apr_brigade_putstrs`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3095) — This function writes an unspecified number of strings into a bucket brigade.
- [`seq\apr_brigade_split`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3110) — Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade.
- [`seq\apr_brigade_split_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3123) — Move the buckets from the tail end of the existing brigade b into the brigade a.
- [`seq\apr_brigade_split_line`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3137) — Split a brigade to represent one LF line.
- [`seq\apr_brigade_to_iovec`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3152) — Create an iovec of the elements in a bucket_brigade... return number of elements used.
- [`seq\apr_brigade_vprintf`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3166) — Evaluate a printf and put the resulting string at the end of the bucket brigade.
- [`seq\apr_brigade_vputstrs`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3182) — This function writes a list of strings into a bucket brigade.
- [`seq\apr_brigade_write`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3197) — This function writes a string into a bucket brigade.
- [`seq\apr_brigade_writev`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3213) — This function writes multiple strings into a bucket brigade.

### Block types and operations

| Arguments | Meaning and use |
| --- | --- |
| `b`, `list`, `a` | The selected family’s container: array, table, queue, list or brigade. Indices and operations refer to that instance. |
| `b`, `data`, `buf`, `nbyte`, `start`, `length`, `point`, `fd` | A bucket describes memory, a file, mmap, pipe or socket. Offset/length selects a range; allocator/pool determines bucket memory and lifetime. |

- [`seq\apr_bucket_alloc`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3229) — Allocate memory for use by the buckets.
- [`seq\apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3242) — Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.
- [`seq\apr_bucket_alloc_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3255) — Create a bucket allocator.
- [`seq\apr_bucket_alloc_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3267) — Create a bucket allocator.
- [`seq\apr_bucket_alloc_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3279) — Destroy a bucket allocator.
- [`seq\apr_bucket_copy_notimpl`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3291) — A place holder function that signifies that the copy function was not implemented for this bucket
- [`seq\apr_bucket_destroy_noop`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3304) — A place holder function that signifies that this bucket does not need to do anything special to be destroyed.
- [`seq\apr_bucket_eos_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3316) — Create an End of Stream bucket.
- [`seq\apr_bucket_eos_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3328) — Make the bucket passed in an EOS bucket.
- [`seq\apr_bucket_file_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3340)
- [`seq\apr_bucket_file_enable_mmap`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3356) — Enable or disable memory-mapping for a FILE bucket (default is enabled)
- [`seq\apr_bucket_file_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3369)
- [`seq\apr_bucket_flush_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3398) — Create a flush bucket.
- [`seq\apr_bucket_flush_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3410) — Make the bucket passed in a FLUSH bucket.
- [`seq\apr_bucket_free`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3422) — Free memory previously allocated with apr_bucket_alloc().
- [`seq\apr_bucket_immortal_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3464) — Create a bucket referring to long-lived data.
- [`seq\apr_bucket_immortal_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3478) — Make the bucket passed in a bucket refer to long-lived data
- [`seq\apr_bucket_mmap_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3492) — Create a bucket referring to mmap()ed memory.
- [`seq\apr_bucket_mmap_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3507) — Make the bucket passed in a bucket refer to an MMAP'ed file
- [`seq\apr_bucket_pipe_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3522) — Create a bucket referring to a pipe.
- [`seq\apr_bucket_pipe_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3535) — Make the bucket passed in a bucket refer to a pipe
- [`seq\apr_bucket_setaside_noop`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3578) — This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function.
- [`seq\apr_bucket_setaside_notimpl`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3591) — A place holder function that signifies that the setaside function was not implemented for this bucket
- [`seq\apr_bucket_shared_copy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3604) — Copy a refcounted bucket, incrementing the reference count.
- [`seq\apr_bucket_shared_destroy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3617)
- [`seq\apr_bucket_shared_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3629)
- [`seq\apr_bucket_shared_split`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3644) — Split a bucket into two at the given point, and adjust the refcount to the underlying data.
- [`seq\apr_bucket_simple_copy`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3657) — Copy a simple bucket.
- [`seq\apr_bucket_simple_split`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3670) — Split a simple bucket into two at the given point.
- [`seq\apr_bucket_socket_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3683) — Create a bucket referring to a socket.
- [`seq\apr_bucket_socket_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3696) — Make the bucket passed in a bucket refer to a socket
- [`seq\apr_bucket_split_notimpl`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3709) — A place holder function that signifies that the split function was not implemented for this bucket
- [`seq\apr_bucket_transient_create`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3722) — Create a bucket referring to data on the stack.
- [`seq\apr_bucket_transient_make`](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3#L3736) — Make the bucket passed in a bucket refer to stack data

### Numeric helper

| Arguments | Meaning and use |
| --- | --- |
| `s`, `z` | For kf_gammap, s is the shape parameter and z the upper integration limit of the regularized lower incomplete gamma function P(s, z). |

- [`seq\kf_gammap`](../../docs/core_catalog/bindings/base_klib.lm3#L1307)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
