# Buffers and stream blocks

Buffers and stream blocks — the Apache APR-util and klib libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Group: `seq`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_klib.lm3) | [Catalog](../../docs/core_catalog/catalog/base_klib.lmx) |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx) |

<a id="purpose-buffers"></a>
## Buffers and stream blocks

- [`seq\apr_brigade_cleanup`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L152) — empty out an entire bucket brigade.
- [`seq\apr_brigade_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L153) — Create a new bucket brigade.
- [`seq\apr_brigade_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L154) — destroy an entire bucket brigade.
- [`seq\apr_brigade_flatten`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L155) — Take a bucket brigade and store the data in a flat char*
- [`seq\apr_brigade_insert_file`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L157) — Utility function to insert a file (or a segment of a file) onto the end of the brigade.
- [`seq\apr_brigade_length`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L158)
- [`seq\apr_brigade_partition`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L159) — Partition a bucket brigade at a given offset (in bytes from the start of the brigade).
- [`seq\apr_brigade_pflatten`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L160) — Creates a pool-allocated string representing a flat bucket brigade
- [`seq\apr_brigade_printf`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L161) — Evaluate a printf and put the resulting string at the end of the bucket brigade.
- [`seq\apr_brigade_putc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L162) — This function writes a character into a bucket brigade.
- [`seq\apr_brigade_puts`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L163) — This function writes a string into a bucket brigade.
- [`seq\apr_brigade_putstrs`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L164) — This function writes an unspecified number of strings into a bucket brigade.
- [`seq\apr_brigade_split`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L165) — Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade.
- [`seq\apr_brigade_split_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L166) — Move the buckets from the tail end of the existing brigade b into the brigade a.
- [`seq\apr_brigade_split_line`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L167) — Split a brigade to represent one LF line.
- [`seq\apr_brigade_to_iovec`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L168) — Create an iovec of the elements in a bucket_brigade... return number of elements used.
- [`seq\apr_brigade_vprintf`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L169) — Evaluate a printf and put the resulting string at the end of the bucket brigade.
- [`seq\apr_brigade_vputstrs`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L170) — This function writes a list of strings into a bucket brigade.
- [`seq\apr_brigade_write`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L171) — This function writes a string into a bucket brigade.
- [`seq\apr_brigade_writev`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L172) — This function writes multiple strings into a bucket brigade.
- [`seq\apr_bucket_alloc`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L173) — Allocate memory for use by the buckets.
- [`seq\apr_bucket_alloc_aligned_floor`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L174) — Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.
- [`seq\apr_bucket_alloc_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L175) — Create a bucket allocator.
- [`seq\apr_bucket_alloc_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L176) — Create a bucket allocator.
- [`seq\apr_bucket_alloc_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L177) — Destroy a bucket allocator.
- [`seq\apr_bucket_copy_notimpl`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L179) — A place holder function that signifies that the copy function was not implemented for this bucket
- [`seq\apr_bucket_destroy_noop`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L182) — A place holder function that signifies that this bucket does not need to do anything special to be destroyed.
- [`seq\apr_bucket_eos_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L183) — Create an End of Stream bucket.
- [`seq\apr_bucket_eos_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L184) — Make the bucket passed in an EOS bucket.
- [`seq\apr_bucket_file_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L185)
- [`seq\apr_bucket_file_enable_mmap`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L186) — Enable or disable memory-mapping for a FILE bucket (default is enabled)
- [`seq\apr_bucket_file_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L187)
- [`seq\apr_bucket_flush_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L189) — Create a flush bucket.
- [`seq\apr_bucket_flush_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L190) — Make the bucket passed in a FLUSH bucket.
- [`seq\apr_bucket_free`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L191) — Free memory previously allocated with apr_bucket_alloc().
- [`seq\apr_bucket_immortal_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L194) — Create a bucket referring to long-lived data.
- [`seq\apr_bucket_immortal_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L195) — Make the bucket passed in a bucket refer to long-lived data
- [`seq\apr_bucket_mmap_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L196) — Create a bucket referring to mmap()ed memory.
- [`seq\apr_bucket_mmap_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L197) — Make the bucket passed in a bucket refer to an MMAP'ed file
- [`seq\apr_bucket_pipe_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L198) — Create a bucket referring to a pipe.
- [`seq\apr_bucket_pipe_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L199) — Make the bucket passed in a bucket refer to a pipe
- [`seq\apr_bucket_setaside_noop`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L204) — This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function.
- [`seq\apr_bucket_setaside_notimpl`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L205) — A place holder function that signifies that the setaside function was not implemented for this bucket
- [`seq\apr_bucket_shared_copy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L206) — Copy a refcounted bucket, incrementing the reference count.
- [`seq\apr_bucket_shared_destroy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L207)
- [`seq\apr_bucket_shared_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L208)
- [`seq\apr_bucket_shared_split`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L209) — Split a bucket into two at the given point, and adjust the refcount to the underlying data.
- [`seq\apr_bucket_simple_copy`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L210) — Copy a simple bucket.
- [`seq\apr_bucket_simple_split`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L211) — Split a simple bucket into two at the given point.
- [`seq\apr_bucket_socket_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L212) — Create a bucket referring to a socket.
- [`seq\apr_bucket_socket_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L213) — Make the bucket passed in a bucket refer to a socket
- [`seq\apr_bucket_split_notimpl`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L215) — A place holder function that signifies that the split function was not implemented for this bucket
- [`seq\apr_bucket_transient_create`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L216) — Create a bucket referring to data on the stack.
- [`seq\apr_bucket_transient_make`](../../docs/core_catalog/catalog/platform_extra_apr_util.lmx#L217) — Make the bucket passed in a bucket refer to stack data
- [`seq\kf_gammap`](../../docs/core_catalog/catalog/base_klib.lmx#L325)

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
