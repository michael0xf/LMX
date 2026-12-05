# Filesystem paths

Filesystem paths — the cwalk, gb, tinydir and whereami libraries.

[All operator groups](../operators.en.md)

Group: `os\path`.

A path can be split into a root, directory and name, joined with another part or normalized. Transforming a path string and reading filesystem state are separate operations; the latter accesses an actual file or directory.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| whereami | [Help](../../docs/core_catalog/bindings/extras_whereami.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_whereami.lm3) | Discover the current executable or module path using the selected host implementation. |
| tinydir | [Help](../../docs/core_catalog/bindings/systems_tinydir.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_tinydir.lm3) | Directory traversal and file-property queries. |
| cwalk | [Help](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_paths_cwalk.lm3) | Filesystem-independent path manipulation handles roots, separators and dot segments without opening files. |

## Contents

- [Path components](#purpose-parts)
- [Joining and normalization](#purpose-compose)
- [Path checking and comparison](#purpose-comparison)

<a id="purpose-parts"></a>
## Path components

Parsing extracts the root, directory, name and extension without reading file contents.

- `os\path\cwk_path_change_basename` — Changes the basename of a file path.
- `os\path\cwk_path_change_extension` — Changes the extension of a file path.
- `os\path\cwk_path_change_root` — Changes the root of a path.
- `os\path\cwk_path_change_segment` — Changes the content of a segment.
- `os\path\cwk_path_get_basename` — Gets the basename of a file path.
- `os\path\cwk_path_get_dirname` — Gets the dirname of a file path.
- `os\path\cwk_path_get_extension` — Gets the extension of a file path.
- `os\path\cwk_path_get_first_segment` — Gets the first segment of a path.
- `os\path\cwk_path_get_last_segment` — Gets the last segment of the path.
- `os\path\cwk_path_get_next_segment` — Advances to the next segment.
- `os\path\cwk_path_get_previous_segment` — Moves to the previous segment.
- `os\path\cwk_path_get_root` — Determines the root of a path.
- `os\path\cwk_path_get_segment_type` — Gets the type of the submitted path segment.
- `os\path\cwk_path_has_extension` — Determines whether the file path has an extension.
- `os\path\gb_path_extension`
- `os\path\gb_path_is_root`

<a id="purpose-compose"></a>
## Joining and normalization

Joining respects a path root, while normalization simplifies its textual components.

- `os\path\cwk_path_get_absolute` — Generates an absolute path based on a base.
- `os\path\cwk_path_get_relative` — Generates a relative path based on a base.
- `os\path\cwk_path_is_absolute` — Determine whether the path is absolute or not.
- `os\path\cwk_path_is_relative` — Determine whether the path is relative or not.
- `os\path\cwk_path_join` — Joins two paths together.
- `os\path\cwk_path_join_multiple` — Joins multiple paths together.
- `os\path\cwk_path_normalize`
- `os\path\gb_path_is_absolute`
- `os\path\gb_path_is_relative`

<a id="example-capi_1470bbef0221734d"></a>
### Example: `os\path\cwk_path_normalize`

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

- Select CWK_STYLE_UNIX for this fixture, independent of the host OS, and restore the previous library path style after the isolated test.
- The bound adapter profile must admit nonoverlapping input/output regions; do not rely on upstream in-place support where the LMX bridge is stricter.
- The caller owns both buffers. The returned length excludes the terminator and reports required untruncated length even if capacity were insufficient.

The example check expects: `4`.

[LMX example](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx#L62) · [LMX test](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx#L84)


<a id="purpose-comparison"></a>
## Path checking and comparison

This group combines path comparison with queries about actual files or directories.

- `os\path\cwk_path_get_intersection` — Finds common portions in two paths.
- `os\path\cwk_path_get_style` — Gets the path style configuration.
- `os\path\cwk_path_guess_style` — Guesses the path style.
- `os\path\cwk_path_is_separator` — Checks whether the submitted pointer points to a separator.
- `os\path\cwk_path_set_style` — Configures which path style is used.
- `os\path\gb_path_base_name`
- `os\path\gb_path_get_full_name`
- `os\path\tinydir_close`
- `os\path\tinydir_file_open`
- `os\path\tinydir_next`
- `os\path\tinydir_open`
- `os\path\tinydir_open_sorted`
- `os\path\tinydir_open_subdir_n`
- `os\path\tinydir_readfile`
- `os\path\tinydir_readfile_n`
- `os\path\wai_getExecutablePath`
- `os\path\wai_getModulePath`

<a id="example-capi_5f8b741ff264264e"></a>
### Example: `os\path\wai_getExecutablePath`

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

The example check expects: `expectedPathLength`.

[LMX example](../../docs/core_catalog/bindings/extras_whereami.help.lmx#L52) · [LMX test](../../docs/core_catalog/bindings/extras_whereami.help.lmx#L70)


<a id="example-capi_a1cfc64ca51a6dae"></a>
### Example: `os\path\tinydir_open`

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
| `arg_dir` | An admitted writable tinydir_dir object; this invalid-path branch does not initialize or allocate its directory handle. |
| `arg_path` | `""` — A readable empty NUL-terminated path. |

Conditions of this example:

- No directory is opened on this branch. The fixture owns the output object and should not treat the failed call as a successfully opened iterator.

The example check expects: `-1`.

[LMX example](../../docs/core_catalog/bindings/systems_tinydir.help.lmx#L48) · [LMX test](../../docs/core_catalog/bindings/systems_tinydir.help.lmx#L65)


[All operator groups](../operators.en.md)
