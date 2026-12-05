# Filesystem paths

Filesystem paths — the cwalk, gb, tinydir and whereami libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\path`.

A path can be split into a root, directory and name, joined with another part or normalized. Transforming a path string and reading filesystem state are separate operations; the latter accesses an actual file or directory.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L7912) | Memory, strings, containers, files and system services. |
| whereami | [Help](../../docs/core_catalog/bindings/extras_whereami.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L8192) | Discover the current executable or module path using the selected host implementation. |
| tinydir | [Help](../../docs/core_catalog/bindings/systems_tinydir.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L8022) | Directory traversal and file-property queries. |
| cwalk | [Help](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L7367) | Filesystem-independent path manipulation handles roots, separators and dot segments without opening files. |

## Contents

- [Path components](#purpose-parts)
- [Joining and normalization](#purpose-compose)
- [Path checking and comparison](#purpose-comparison)

<a id="purpose-parts"></a>
## Path components

Parsing extracts the root, directory, name and extension without reading file contents.

| Arguments | Meaning and use |
| --- | --- |
| `path` | The input path string, terminated by NUL. cwalk parsing returns portions of this string without opening a file; its storage must remain available while pointers into it are used. |
| `new_basename`, `new_extension`, `new_root`, `value` | The string replacing the basename, extension, root or selected segment. The resulting complete path is written to buffer. |
| `buffer`, `buffer_size` | The output buffer and its byte capacity, including room for NUL. The change functions return the full required length excluding NUL even when truncated; a complete result needs the returned length + 1 bytes. |
| `basename`, `extension`, `length` | basename and extension receive a pointer into path; length receives the matched portion's byte length. A cwalk extension starts with the dot; use its outputs only when true is returned. get_dirname and get_root write the length of a leading path portion to length. The extracted portion is not necessarily NUL-terminated at its boundary. |
| `segment` | The cwalk traversal structure: get_first_segment/get_last_segment fill it from path; get_next_segment/get_previous_segment advance its position. get_segment_type reads the selected segment; change_segment uses its source path and selected portion. |

- [`os\path\cwk_path_change_basename`](../../docs/core_catalog/bindings/os.lm2#L8236) — Changes the basename of a file path.
- [`os\path\cwk_path_change_extension`](../../docs/core_catalog/bindings/os.lm2#L8237) — Changes the extension of a file path.
- [`os\path\cwk_path_change_root`](../../docs/core_catalog/bindings/os.lm2#L8238) — Changes the root of a path.
- [`os\path\cwk_path_change_segment`](../../docs/core_catalog/bindings/os.lm2#L8239) — Changes the content of a segment.
- [`os\path\cwk_path_get_basename`](../../docs/core_catalog/bindings/os.lm2#L8241) — Gets the basename of a file path.
- [`os\path\cwk_path_get_dirname`](../../docs/core_catalog/bindings/os.lm2#L8242) — Gets the dirname of a file path.
- [`os\path\cwk_path_get_extension`](../../docs/core_catalog/bindings/os.lm2#L8243) — Gets the extension of a file path.
- [`os\path\cwk_path_get_first_segment`](../../docs/core_catalog/bindings/os.lm2#L8244) — Gets the first segment of a path.
- [`os\path\cwk_path_get_last_segment`](../../docs/core_catalog/bindings/os.lm2#L8246) — Gets the last segment of the path.
- [`os\path\cwk_path_get_next_segment`](../../docs/core_catalog/bindings/os.lm2#L8247) — Advances to the next segment.
- [`os\path\cwk_path_get_previous_segment`](../../docs/core_catalog/bindings/os.lm2#L8248) — Moves to the previous segment.
- [`os\path\cwk_path_get_root`](../../docs/core_catalog/bindings/os.lm2#L8250) — Determines the root of a path.
- [`os\path\cwk_path_get_segment_type`](../../docs/core_catalog/bindings/os.lm2#L8251) — Gets the type of the submitted path segment.
- [`os\path\cwk_path_has_extension`](../../docs/core_catalog/bindings/os.lm2#L8254) — Determines whether the file path has an extension.
- [`os\path\path_extension`](../../docs/core_catalog/bindings/os.lm2#L8263)
- [`os\path\path_is_root`](../../docs/core_catalog/bindings/os.lm2#L8267)

<a id="purpose-compose"></a>
## Joining and normalization

Joining respects a path root, while normalization simplifies its textual components.

| Arguments | Meaning and use |
| --- | --- |
| `base`, `base_directory`, `path` | For get_absolute, base supplies the base path and path supplies the path to resolve. For get_relative, base_directory is the directory relative to which the target path is expressed. normalize and is_absolute/is_relative take only path. |
| `path_a`, `path_b`, `paths` | join combines the two strings path_a and path_b; join_multiple takes a paths array terminated by a NULL pointer. Each path string is NUL-terminated. |
| `buffer`, `buffer_size` | The output buffer and its byte capacity including room for NUL. The return value is the complete result length excluding NUL; compare it with buffer_size to detect truncation. Storing the complete result requires one byte more than the returned length. |

- [`os\path\cwk_path_get_absolute`](../../docs/core_catalog/bindings/os.lm2#L8240) — Generates an absolute path based on a base.
- [`os\path\cwk_path_get_relative`](../../docs/core_catalog/bindings/os.lm2#L8249) — Generates a relative path based on a base.
- [`os\path\cwk_path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L8255) — Determine whether the path is absolute or not.
- [`os\path\cwk_path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L8256) — Determine whether the path is relative or not.
- [`os\path\cwk_path_join`](../../docs/core_catalog/bindings/os.lm2#L8258) — Joins two paths together.
- [`os\path\cwk_path_join_multiple`](../../docs/core_catalog/bindings/os.lm2#L8259) — Joins multiple paths together.
- [`os\path\cwk_path_normalize`](../../docs/core_catalog/bindings/os.lm2#L8260)
- [`os\path\path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L8265)
- [`os\path\path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L8266)

<a id="example-capi_1470bbef0221734d"></a>
### Example: `os\path\cwk_path_normalize`

Normalize /a/./b/../c using Unix path rules; the result /a/c has four bytes.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\path\cwalk\prepared\cwk_path_normalize(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_path` | A readable NUL-terminated string /a/./b/../c. |
| `arg_buffer` | A distinct writable destination buffer with capacity at least eight bytes. |
| `arg_buffer_size` | `8` — Destination byte capacity, including room for a NUL terminator. |

Conditions of this example:

- Select CWK_STYLE_UNIX for this fixture, independent of the host OS, and restore the previous library path style after the isolated test.
- The bound adapter profile must admit nonoverlapping input/output regions; do not rely on upstream in-place support where the LMX bridge is stricter.
- The caller owns both buffers. The returned length excludes the terminator and reports required untruncated length even if capacity were insufficient.

The example check expects: `4`.

[LMX example](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx#L64) · [LMX test](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx#L85)


<a id="purpose-comparison"></a>
## Path checking and comparison

This group combines path comparison with queries about actual files or directories.

| Arguments | Meaning and use |
| --- | --- |
| `path_base`, `path_other` | The two paths for cwk_path_get_intersection; its result is the byte length of the matching prefix of path_base. |
| `path`, `str`, `style` | path is the path string to inspect. cwk_path_is_separator checks the character at str within a NUL-terminated string. style selects CWK_STYLE_UNIX or CWK_STYLE_WINDOWS rules; get_style takes no arguments and guess_style infers a style from path. |
| `a` | The gb allocator used for the gb_path_get_full_name result. The caller owns the returned string and frees it through the same allocator. |
| `dir`, `path` | tinydir_open/tinydir_open_sorted open the directory at path and fill dir. tinydir_next advances ordinary traversal while dir.has_next is set; tinydir_close releases dir resources. |
| `file` | The output tinydir_file record: file_open fills it from path, readfile from the current dir entry, and readfile_n from a selected index. |
| `i` | An index from 0 to dir.n_files − 1 for a directory opened with tinydir_open_sorted. readfile_n obtains that record; open_subdir_n opens the selected subdirectory in the same dir. |
| `out`, `capacity` | The whereami buffer and its byte capacity. First call with out = NULL and capacity = 0 to obtain the path length; allocate length + 1 bytes, call again, and append NUL yourself. whereami does not append NUL. The return value is the length excluding NUL, or -1 on failure. |
| `dirname_length` | An optional whereami output pointer for the directory portion's length. It is filled only when capacity is sufficient; NULL means the length is not needed. |

- [`os\path\cwk_path_get_intersection`](../../docs/core_catalog/bindings/os.lm2#L8245) — Finds common portions in two paths.
- [`os\path\cwk_path_get_style`](../../docs/core_catalog/bindings/os.lm2#L8252) — Gets the path style configuration.
- [`os\path\cwk_path_guess_style`](../../docs/core_catalog/bindings/os.lm2#L8253) — Guesses the path style.
- [`os\path\cwk_path_is_separator`](../../docs/core_catalog/bindings/os.lm2#L8257) — Checks whether the submitted pointer points to a separator.
- [`os\path\cwk_path_set_style`](../../docs/core_catalog/bindings/os.lm2#L8261) — Configures which path style is used.
- [`os\path\path_base_name`](../../docs/core_catalog/bindings/os.lm2#L8262)
- [`os\path\path_get_full_name`](../../docs/core_catalog/bindings/os.lm2#L8264)
- [`os\path\tinydir_close`](../../docs/core_catalog/bindings/os.lm2#L8268)
- [`os\path\tinydir_file_open`](../../docs/core_catalog/bindings/os.lm2#L8269)
- [`os\path\tinydir_next`](../../docs/core_catalog/bindings/os.lm2#L8270)
- [`os\path\tinydir_open`](../../docs/core_catalog/bindings/os.lm2#L8271)
- [`os\path\tinydir_open_sorted`](../../docs/core_catalog/bindings/os.lm2#L8272)
- [`os\path\tinydir_open_subdir_n`](../../docs/core_catalog/bindings/os.lm2#L8273)
- [`os\path\tinydir_readfile`](../../docs/core_catalog/bindings/os.lm2#L8274)
- [`os\path\tinydir_readfile_n`](../../docs/core_catalog/bindings/os.lm2#L8275)
- [`os\path\wai_getExecutablePath`](../../docs/core_catalog/bindings/os.lm2#L8276)
- [`os\path\wai_getModulePath`](../../docs/core_catalog/bindings/os.lm2#L8277)

<a id="example-capi_5f8b741ff264264e"></a>
### Example: `os\path\wai_getExecutablePath`

Probe the exact executable-path byte length without writing a destination buffer.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\path\whereami\prepared\wai_getExecutablePath(request := activeRequest)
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

The example check expects: `expectedPathLength`.

[LMX example](../../docs/core_catalog/bindings/extras_whereami.help.lmx#L54) · [LMX test](../../docs/core_catalog/bindings/extras_whereami.help.lmx#L71)


<a id="example-capi_a1cfc64ca51a6dae"></a>
### Example: `os\path\tinydir_open`

Reject the empty directory path with return value -1.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: os\path\tinydir\prepared\tinydir_open(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_dir` | An admitted writable tinydir_dir object; this invalid-path branch does not initialize or allocate its directory handle. |
| `arg_path` | `""` — A readable empty NUL-terminated path. |

Conditions of this example:

- No directory is opened on this branch. The fixture owns the output object and should not treat the failed call as a successfully opened iterator.

The example check expects: `-1`.

[LMX example](../../docs/core_catalog/bindings/systems_tinydir.help.lmx#L50) · [LMX test](../../docs/core_catalog/bindings/systems_tinydir.help.lmx#L66)


[All operator groups](../operators.en.md)
