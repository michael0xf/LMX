# Filesystem paths

[All operator groups](../operators.en.md)

Group: `os\path`.

## Libraries

- [gb](#library-bundles-extra-gb)
- [whereami](#library-extras-whereami)
- [tinydir](#library-systems-tinydir)
- [cwalk](#library-text-paths-cwalk)

<a id="library-bundles-extra-gb"></a>
## gb

C utilities covering memory, strings, containers and platform services. Use the exact platform profile and each returned allocation owner.

[Library help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) · [Operation catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\path\gb_path_base_name`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2075) | `GB_DEF char const * gb_path_base_name ( char const * path )` |
| [`os\path\gb_path_extension`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2076) | `GB_DEF char const * gb_path_extension ( char const * path )` |
| [`os\path\gb_path_get_full_name`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2077) | `GB_DEF char * gb_path_get_full_name ( gbAllocator a , char const * path )` |
| [`os\path\gb_path_is_absolute`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2072) | `GB_DEF b32 gb_path_is_absolute ( char const * path )` |
| [`os\path\gb_path_is_relative`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2073) | `GB_DEF b32 gb_path_is_relative ( char const * path )` |
| [`os\path\gb_path_is_root`](../../third_party/lmx_c99_compact/vendor/gb/gb.h#L2074) | `GB_DEF b32 gb_path_is_root ( char const * path )` |

<a id="library-extras-whereami"></a>
## whereami

Discover the current executable or module path using the selected host implementation. Returned path bytes are not automatically NUL-terminated.

[Library help](../../docs/core_catalog/bindings/extras_whereami.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/extras_whereami.lm3) · [Operation catalog](../../docs/core_catalog/catalog/extras_whereami.lmx)

### Example

Probe the exact executable-path byte length without writing a destination buffer.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_extras_whereami\capi_5f8b741ff264264e(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `out` | Admitted null char pointer; this is the documented length-probe form. |
| `capacity` | `0` — No destination buffer is supplied. |
| `dirname_length` | Admitted null int pointer; the dirname length is not requested. |

Conditions of this example:

- The host fixture supplies the independently known executable-path byte length as a positive int.
- Use an explicitly supported native host; this operation cannot be made OS-independent.

Expected value used by the example check: `expectedPathLength`.

[Example, result check and source references](../../docs/core_catalog/bindings/extras_whereami.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\path\wai_getExecutablePath`](../../third_party/lmx_c99_compact/vendor/whereami/src/whereami.h#L41) | `int wai_getExecutablePath ( char * out , int capacity , int * dirname_length )` |
| [`os\path\wai_getModulePath`](../../third_party/lmx_c99_compact/vendor/whereami/src/whereami.h#L63) | `int wai_getModulePath ( char * out , int capacity , int * dirname_length )` |

<a id="library-systems-tinydir"></a>
## tinydir

Portable directory iteration validates path arguments before opening an operating-system directory handle.

[Library help](../../docs/core_catalog/bindings/systems_tinydir.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/systems_tinydir.lm3) · [Operation catalog](../../docs/core_catalog/catalog/systems_tinydir.lmx)

### Example

Reject the empty directory path with return value -1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_systems_tinydir\capi_a1cfc64ca51a6dae(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_dir` | An admitted writable tinydir\_dir object; this invalid-path branch does not initialize or allocate its directory handle. |
| `arg_path` | `""` — A readable empty NUL-terminated path. |

Conditions of this example:

- No directory is opened on this branch. The fixture owns the output object and should not treat the failed call as a successfully opened iterator.

The example check expects: `-1`.

[Example, result check and source references](../../docs/core_catalog/bindings/systems_tinydir.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\path\tinydir_close`](../../third_party/lmx_c99_compact/vendor/tinydir/tinydir.h#L242) | `__attribute__ ( ( unused ) ) static void tinydir_close ( tinydir_dir * dir )` |
| [`os\path\tinydir_file_open`](../../third_party/lmx_c99_compact/vendor/tinydir/tinydir.h#L254) | `__attribute__ ( ( unused ) ) static int tinydir_file_open ( tinydir_file * file , const char * path )` |
| [`os\path\tinydir_next`](../../third_party/lmx_c99_compact/vendor/tinydir/tinydir.h#L245) | `__attribute__ ( ( unused ) ) static int tinydir_next ( tinydir_dir * dir )` |
| [`os\path\tinydir_open`](../../third_party/lmx_c99_compact/vendor/tinydir/tinydir.h#L238) | `__attribute__ ( ( unused ) ) static int tinydir_open ( tinydir_dir * dir , const char * path )` |
| [`os\path\tinydir_open_sorted`](../../third_party/lmx_c99_compact/vendor/tinydir/tinydir.h#L240) | `__attribute__ ( ( unused ) ) static int tinydir_open_sorted ( tinydir_dir * dir , const char * path )` |
| [`os\path\tinydir_open_subdir_n`](../../third_party/lmx_c99_compact/vendor/tinydir/tinydir.h#L251) | `__attribute__ ( ( unused ) ) static int tinydir_open_subdir_n ( tinydir_dir * dir , size_t i )` |
| [`os\path\tinydir_readfile`](../../third_party/lmx_c99_compact/vendor/tinydir/tinydir.h#L247) | `__attribute__ ( ( unused ) ) static int tinydir_readfile ( const tinydir_dir * dir , tinydir_file * file )` |
| [`os\path\tinydir_readfile_n`](../../third_party/lmx_c99_compact/vendor/tinydir/tinydir.h#L249) | `__attribute__ ( ( unused ) ) static int tinydir_readfile_n ( const tinydir_dir * dir , tinydir_file * file , size_t i )` |

<a id="library-text-paths-cwalk"></a>
## cwalk

Filesystem-independent path manipulation handles roots, separators and dot segments without opening files.

[Library help](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx) · [LMX adapters](../../docs/core_catalog/bindings/text_paths_cwalk.lm3) · [Operation catalog](../../docs/core_catalog/catalog/text_paths_cwalk.lmx)

### Example

Normalize /a/./b/../c using Unix path rules; the result /a/c has four bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_text_paths_cwalk\capi_1470bbef0221734d(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_path` | A readable NUL-terminated string /a/./b/../c. |
| `arg_buffer` | A distinct writable destination buffer with capacity at least eight bytes. |
| `arg_buffer_size` | `8` — Destination byte capacity, including room for a NUL terminator. |

Conditions of this example:

- Select CWK\_STYLE\_UNIX for this fixture, independent of the host OS, and restore the previous library path style after the isolated test.
- The bound adapter profile must admit nonoverlapping input/output regions; do not rely on upstream in-place support where the LMX bridge is stricter.
- The caller owns both buffers. The returned length excludes the terminator and reports required untruncated length even if capacity were insufficient.

The example check expects: `4`.

[Example, result check and source references](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx)

### Operations

The first column gives the catalog path; the declaration describes the C interface.

| Operation | Reference and C signature |
| --- | --- |
| [`os\path\cwk_path_change_basename`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L249) | Changes the basename of a file path. `CWK_PUBLIC size_t cwk_path_change_basename ( const char * path , const char * new_basename , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_change_extension`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L315) | Changes the extension of a file path. `CWK_PUBLIC size_t cwk_path_change_extension ( const char * path , const char * new_extension , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_change_root`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L188) | Changes the root of a path. `CWK_PUBLIC size_t cwk_path_change_root ( const char * path , const char * new_root , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_change_segment`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L443) | Changes the content of a segment. `CWK_PUBLIC size_t cwk_path_change_segment ( struct cwk_segment * segment , const char * value , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_get_absolute`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L93) | Generates an absolute path based on a base. `CWK_PUBLIC size_t cwk_path_get_absolute ( const char * base , const char * path , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_get_basename`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L228) | Gets the basename of a file path. `CWK_PUBLIC void cwk_path_get_basename ( const char * path , const char * * basename , size_t * length )` |
| [`os\path\cwk_path_get_dirname`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L263) | Gets the dirname of a file path. `CWK_PUBLIC void cwk_path_get_dirname ( const char * path , size_t * length )` |
| [`os\path\cwk_path_get_extension`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L280) | Gets the extension of a file path. `CWK_PUBLIC bool cwk_path_get_extension ( const char * path , const char * * extension , size_t * length )` |
| [`os\path\cwk_path_get_first_segment`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L368) | Gets the first segment of a path. `CWK_PUBLIC bool cwk_path_get_first_segment ( const char * path , struct cwk_segment * segment )` |
| [`os\path\cwk_path_get_intersection`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L354) | Finds common portions in two paths. `CWK_PUBLIC size_t cwk_path_get_intersection ( const char * path_base , const char * path_other )` |
| [`os\path\cwk_path_get_last_segment`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L384) | Gets the last segment of the path. `CWK_PUBLIC bool cwk_path_get_last_segment ( const char * path , struct cwk_segment * segment )` |
| [`os\path\cwk_path_get_next_segment`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L397) | Advances to the next segment. `CWK_PUBLIC bool cwk_path_get_next_segment ( struct cwk_segment * segment )` |
| [`os\path\cwk_path_get_previous_segment`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L410) | Moves to the previous segment. `CWK_PUBLIC bool cwk_path_get_previous_segment ( struct cwk_segment * segment )` |
| [`os\path\cwk_path_get_relative`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L114) | Generates a relative path based on a base. `CWK_PUBLIC size_t cwk_path_get_relative ( const char * base_directory , const char * path , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_get_root`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L169) | Determines the root of a path. `CWK_PUBLIC void cwk_path_get_root ( const char * path , size_t * length )` |
| [`os\path\cwk_path_get_segment_type`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L423) | Gets the type of the submitted path segment. `CWK_PUBLIC enum cwk_segment_type cwk_path_get_segment_type ( const struct cwk_segment * segment )` |
| [`os\path\cwk_path_get_style`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L492) | Gets the path style configuration. `CWK_PUBLIC enum cwk_path_style cwk_path_get_style ( void )` |
| [`os\path\cwk_path_guess_style`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L469) | Guesses the path style. `CWK_PUBLIC enum cwk_path_style cwk_path_guess_style ( const char * path )` |
| [`os\path\cwk_path_has_extension`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L292) | Determines whether the file path has an extension. `CWK_PUBLIC bool cwk_path_has_extension ( const char * path )` |
| [`os\path\cwk_path_is_absolute`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L200) | Determine whether the path is absolute or not. `CWK_PUBLIC bool cwk_path_is_absolute ( const char * path )` |
| [`os\path\cwk_path_is_relative`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L211) | Determine whether the path is relative or not. `CWK_PUBLIC bool cwk_path_is_relative ( const char * path )` |
| [`os\path\cwk_path_is_separator`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L457) | Checks whether the submitted pointer points to a separator. `CWK_PUBLIC bool cwk_path_is_separator ( const char * str )` |
| [`os\path\cwk_path_join`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L135) | Joins two paths together. `CWK_PUBLIC size_t cwk_path_join ( const char * path_a , const char * path_b , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_join_multiple`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L156) | Joins multiple paths together. `CWK_PUBLIC size_t cwk_path_join_multiple ( const char * * paths , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_normalize`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L340) | `CWK_PUBLIC size_t cwk_path_normalize ( const char * path , char * buffer , size_t buffer_size )` |
| [`os\path\cwk_path_set_style`](../../third_party/lmx_c99_compact/vendor/cwalk/include/cwalk.h#L482) | Configures which path style is used. `CWK_PUBLIC void cwk_path_set_style ( enum cwk_path_style style )` |

[All operator groups](../operators.en.md)
