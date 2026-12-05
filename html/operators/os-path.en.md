# Filesystem paths

Filesystem paths — the cwalk, gb, tinydir and whereami libraries.

[All operator groups](../operators.en.md)

Group: `os\path`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| whereami | [Help](../../docs/core_catalog/bindings/extras_whereami.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_whereami.lm3) | [Catalog](../../docs/core_catalog/catalog/extras_whereami.lmx) |
| tinydir | [Help](../../docs/core_catalog/bindings/systems_tinydir.help.lmx) | [Adapters](../../docs/core_catalog/bindings/systems_tinydir.lm3) | [Catalog](../../docs/core_catalog/catalog/systems_tinydir.lmx) |
| cwalk | [Help](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx) | [Adapters](../../docs/core_catalog/bindings/text_paths_cwalk.lm3) | [Catalog](../../docs/core_catalog/catalog/text_paths_cwalk.lmx) |

## Contents

- [Path components](#purpose-parts)
- [Joining and normalization](#purpose-compose)
- [Path checking and comparison](#purpose-comparison)

<a id="purpose-parts"></a>
## Path components

- [`os\path\cwk_path_change_basename`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L41) — Changes the basename of a file path.
- [`os\path\cwk_path_change_extension`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L42) — Changes the extension of a file path.
- [`os\path\cwk_path_change_root`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L43) — Changes the root of a path.
- [`os\path\cwk_path_change_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L44) — Changes the content of a segment.
- [`os\path\cwk_path_get_basename`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L46) — Gets the basename of a file path.
- [`os\path\cwk_path_get_dirname`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L47) — Gets the dirname of a file path.
- [`os\path\cwk_path_get_extension`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L48) — Gets the extension of a file path.
- [`os\path\cwk_path_get_first_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L49) — Gets the first segment of a path.
- [`os\path\cwk_path_get_last_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L51) — Gets the last segment of the path.
- [`os\path\cwk_path_get_next_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L52) — Advances to the next segment.
- [`os\path\cwk_path_get_previous_segment`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L53) — Moves to the previous segment.
- [`os\path\cwk_path_get_root`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L55) — Determines the root of a path.
- [`os\path\cwk_path_get_segment_type`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L56) — Gets the type of the submitted path segment.
- [`os\path\cwk_path_has_extension`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L59) — Determines whether the file path has an extension.
- [`os\path\gb_path_extension`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L545)
- [`os\path\gb_path_is_root`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L549)

<a id="purpose-compose"></a>
## Joining and normalization

- [`os\path\cwk_path_get_absolute`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L45) — Generates an absolute path based on a base.
- [`os\path\cwk_path_get_relative`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L54) — Generates a relative path based on a base.
- [`os\path\cwk_path_is_absolute`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L60) — Determine whether the path is absolute or not.
- [`os\path\cwk_path_is_relative`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L61) — Determine whether the path is relative or not.
- [`os\path\cwk_path_join`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L63) — Joins two paths together.
- [`os\path\cwk_path_join_multiple`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L64) — Joins multiple paths together.
- [`os\path\cwk_path_normalize`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L65)
- [`os\path\gb_path_is_absolute`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L547)
- [`os\path\gb_path_is_relative`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L548)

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

[Example and result check](../../docs/core_catalog/bindings/text_paths_cwalk.help.lmx)

<a id="purpose-comparison"></a>
## Path checking and comparison

- [`os\path\cwk_path_get_intersection`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L50) — Finds common portions in two paths.
- [`os\path\cwk_path_get_style`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L57) — Gets the path style configuration.
- [`os\path\cwk_path_guess_style`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L58) — Guesses the path style.
- [`os\path\cwk_path_is_separator`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L62) — Checks whether the submitted pointer points to a separator.
- [`os\path\cwk_path_set_style`](../../docs/core_catalog/catalog/text_paths_cwalk.lmx#L66) — Configures which path style is used.
- [`os\path\gb_path_base_name`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L544)
- [`os\path\gb_path_get_full_name`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L546)
- [`os\path\tinydir_close`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L48)
- [`os\path\tinydir_file_open`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L49)
- [`os\path\tinydir_next`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L50)
- [`os\path\tinydir_open`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L51)
- [`os\path\tinydir_open_sorted`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L52)
- [`os\path\tinydir_open_subdir_n`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L53)
- [`os\path\tinydir_readfile`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L54)
- [`os\path\tinydir_readfile_n`](../../docs/core_catalog/catalog/systems_tinydir.lmx#L55)
- [`os\path\wai_getExecutablePath`](../../docs/core_catalog/catalog/extras_whereami.lmx#L44)
- [`os\path\wai_getModulePath`](../../docs/core_catalog/catalog/extras_whereami.lmx#L45)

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

[Example and result check](../../docs/core_catalog/bindings/extras_whereami.help.lmx)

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

[Example and result check](../../docs/core_catalog/bindings/systems_tinydir.help.lmx)

[All operator groups](../operators.en.md)
