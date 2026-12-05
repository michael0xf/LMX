# Buffers and stream blocks

Buffers and stream blocks — the Apache APR-util and klib libraries.

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)

Group: `seq`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| klib | [Help](../../docs/core_catalog/bindings/base_klib.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_klib.lm3) | Containers, hash tables, strings, sorting and numerical utilities. |
| Apache APR-util | [Help](../../docs/core_catalog/bindings/platform_extra_apr_util.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr_util.lm3) | Additional APR services: encoding, containers, XML and data access. |

<a id="purpose-buffers"></a>
## Buffers and stream blocks

An APR brigade links a sequence of buckets. A bucket can represent memory, a file or a stream; splitting and copying change transfer structure, while flatten collects available bytes into one buffer.

### Sequences of blocks

- `seq\apr_brigade_cleanup` — empty out an entire bucket brigade.
- `seq\apr_brigade_create` — Create a new bucket brigade.
- `seq\apr_brigade_destroy` — destroy an entire bucket brigade.
- `seq\apr_brigade_flatten` — Take a bucket brigade and store the data in a flat char*
- `seq\apr_brigade_insert_file` — Utility function to insert a file (or a segment of a file) onto the end of the brigade.
- `seq\apr_brigade_length`
- `seq\apr_brigade_partition` — Partition a bucket brigade at a given offset (in bytes from the start of the brigade).
- `seq\apr_brigade_pflatten` — Creates a pool-allocated string representing a flat bucket brigade
- `seq\apr_brigade_printf` — Evaluate a printf and put the resulting string at the end of the bucket brigade.
- `seq\apr_brigade_putc` — This function writes a character into a bucket brigade.
- `seq\apr_brigade_puts` — This function writes a string into a bucket brigade.
- `seq\apr_brigade_putstrs` — This function writes an unspecified number of strings into a bucket brigade.
- `seq\apr_brigade_split` — Create a new bucket brigade and move the buckets from the tail end of an existing brigade into the new brigade.
- `seq\apr_brigade_split_ex` — Move the buckets from the tail end of the existing brigade b into the brigade a.
- `seq\apr_brigade_split_line` — Split a brigade to represent one LF line.
- `seq\apr_brigade_to_iovec` — Create an iovec of the elements in a bucket_brigade... return number of elements used.
- `seq\apr_brigade_vprintf` — Evaluate a printf and put the resulting string at the end of the bucket brigade.
- `seq\apr_brigade_vputstrs` — This function writes a list of strings into a bucket brigade.
- `seq\apr_brigade_write` — This function writes a string into a bucket brigade.
- `seq\apr_brigade_writev` — This function writes multiple strings into a bucket brigade.

### Block types and operations

- `seq\apr_bucket_alloc` — Allocate memory for use by the buckets.
- `seq\apr_bucket_alloc_aligned_floor` — Get the aligned size corresponding to the requested size, but minus the allocator(s) overhead such that the allocation would remain in the same boundary.
- `seq\apr_bucket_alloc_create` — Create a bucket allocator.
- `seq\apr_bucket_alloc_create_ex` — Create a bucket allocator.
- `seq\apr_bucket_alloc_destroy` — Destroy a bucket allocator.
- `seq\apr_bucket_copy_notimpl` — A place holder function that signifies that the copy function was not implemented for this bucket
- `seq\apr_bucket_destroy_noop` — A place holder function that signifies that this bucket does not need to do anything special to be destroyed.
- `seq\apr_bucket_eos_create` — Create an End of Stream bucket.
- `seq\apr_bucket_eos_make` — Make the bucket passed in an EOS bucket.
- `seq\apr_bucket_file_create`
- `seq\apr_bucket_file_enable_mmap` — Enable or disable memory-mapping for a FILE bucket (default is enabled)
- `seq\apr_bucket_file_make`
- `seq\apr_bucket_flush_create` — Create a flush bucket.
- `seq\apr_bucket_flush_make` — Make the bucket passed in a FLUSH bucket.
- `seq\apr_bucket_free` — Free memory previously allocated with apr_bucket_alloc().
- `seq\apr_bucket_immortal_create` — Create a bucket referring to long-lived data.
- `seq\apr_bucket_immortal_make` — Make the bucket passed in a bucket refer to long-lived data
- `seq\apr_bucket_mmap_create` — Create a bucket referring to mmap()ed memory.
- `seq\apr_bucket_mmap_make` — Make the bucket passed in a bucket refer to an MMAP'ed file
- `seq\apr_bucket_pipe_create` — Create a bucket referring to a pipe.
- `seq\apr_bucket_pipe_make` — Make the bucket passed in a bucket refer to a pipe
- `seq\apr_bucket_setaside_noop` — This function simply returns APR_SUCCESS to denote that the bucket does not require anything to happen for its setaside() function.
- `seq\apr_bucket_setaside_notimpl` — A place holder function that signifies that the setaside function was not implemented for this bucket
- `seq\apr_bucket_shared_copy` — Copy a refcounted bucket, incrementing the reference count.
- `seq\apr_bucket_shared_destroy`
- `seq\apr_bucket_shared_make`
- `seq\apr_bucket_shared_split` — Split a bucket into two at the given point, and adjust the refcount to the underlying data.
- `seq\apr_bucket_simple_copy` — Copy a simple bucket.
- `seq\apr_bucket_simple_split` — Split a simple bucket into two at the given point.
- `seq\apr_bucket_socket_create` — Create a bucket referring to a socket.
- `seq\apr_bucket_socket_make` — Make the bucket passed in a bucket refer to a socket
- `seq\apr_bucket_split_notimpl` — A place holder function that signifies that the split function was not implemented for this bucket
- `seq\apr_bucket_transient_create` — Create a bucket referring to data on the stack.
- `seq\apr_bucket_transient_make` — Make the bucket passed in a bucket refer to stack data

### Numeric helper

- `seq\kf_gammap`

[All operator groups](../operators.en.md) · [Sequences](seq.en.md)
