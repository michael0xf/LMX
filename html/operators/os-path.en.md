# Filesystem paths

Filesystem paths — the cwalk, gb, tinydir and whereami libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\path`.

A path can be split into a root, directory and name, joined with another part or normalized. Transforming a path string and reading filesystem state are separate operations; the latter accesses an actual file or directory.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5202) | Memory, strings, containers, files and system services. |
| whereami | [Help](../../docs/core_catalog/bindings/extras_whereami.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5361) | Discover the current executable or module path using the selected host implementation. |
| tinydir | [Help](../../docs/core_catalog/bindings/systems_tinydir.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5258) | Directory traversal and file-property queries. |
| cwalk | [Help](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L4818) | Filesystem-independent path manipulation handles roots, separators and dot segments without opening files. |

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

- [`os\path\cwk_path_change_basename`](../../docs/core_catalog/bindings/os.lm2#L4987)

  Changes the basename of a file path.

  **Result:** Returns the size which the complete new path would have if it was
  not truncated.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_change_basename(path := input_path; new_basename := input_new_basename; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:231](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L231) · [cwalk.h:249](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_69c121dbf7dbe341).

- [`os\path\cwk_path_change_extension`](../../docs/core_catalog/bindings/os.lm2#L5004)

  Changes the extension of a file path.

  **Result:** Returns the total size which the output would have if it was not
  truncated.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_change_extension(path := input_path; new_extension := input_new_extension; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:294](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L294) · [cwalk.h:315](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_a8bd7373d7c02b53).

- [`os\path\cwk_path_change_root`](../../docs/core_catalog/bindings/os.lm2#L5021)

  Changes the root of a path.

  **Result:** Returns the total amount of characters of the new path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_change_root(path := input_path; new_root := input_new_root; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:171](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L171) · [cwalk.h:188](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_723ee1a29966d7d8).

- [`os\path\cwk_path_change_segment`](../../docs/core_catalog/bindings/os.lm2#L5141)

  Changes the content of a segment.

  **Result:** Returns the total size which would have been written if the output
  was not truncated.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_change_segment(segment := input_segment; value := input_value; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:426](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L426) · [cwalk.h:443](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_8ee943a741172dff).

- [`os\path\cwk_path_get_basename`](../../docs/core_catalog/bindings/os.lm2#L5057)

  Gets the basename of a file path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_basename(path := input_path; basename := input_basename; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:213](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L213) · [cwalk.h:228](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_f6ccd4486c2de713).

- [`os\path\cwk_path_get_dirname`](../../docs/core_catalog/bindings/os.lm2#L5100)

  Gets the dirname of a file path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_dirname(path := input_path; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:252](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L252) · [cwalk.h:263](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_1c7dbb91c503421f).

- [`os\path\cwk_path_get_extension`](../../docs/core_catalog/bindings/os.lm2#L5072)

  Gets the extension of a file path.

  **Result:** Returns true if an extension is found or false otherwise.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_extension(path := input_path; extension := input_extension; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:265](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L265) · [cwalk.h:280](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_490390dac14bebc0).

- [`os\path\cwk_path_get_first_segment`](../../docs/core_catalog/bindings/os.lm2#L5035)

  Gets the first segment of a path.

  **Result:** Returns true if there is a segment or false if there is none.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_first_segment(path := input_path; segment := input_segment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:357](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L357) · [cwalk.h:368](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_a3ed9c04ac6e8da5).

- [`os\path\cwk_path_get_last_segment`](../../docs/core_catalog/bindings/os.lm2#L5043)

  Gets the last segment of the path.

  **Result:** Returns true if there is a segment or false if there is none.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_last_segment(path := input_path; segment := input_segment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:371](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L371) · [cwalk.h:384](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_d21933e8977a4e19).

- [`os\path\cwk_path_get_next_segment`](../../docs/core_catalog/bindings/os.lm2#L4911)

  Advances to the next segment.

  **Result:** Returns true if another segment was found or false otherwise.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_next_segment(segment := input_segment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:387](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L387) · [cwalk.h:397](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_6cdac48814727d0f).

- [`os\path\cwk_path_get_previous_segment`](../../docs/core_catalog/bindings/os.lm2#L4918)

  Moves to the previous segment.

  **Result:** Returns true if there is a segment before this one or false
  otherwise.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_previous_segment(segment := input_segment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:399](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L399) · [cwalk.h:410](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_a367a53e0140b6f9).

- [`os\path\cwk_path_get_root`](../../docs/core_catalog/bindings/os.lm2#L5107)

  Determines the root of a path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_root(path := input_path; length := input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:159](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L159) · [cwalk.h:169](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_ca73545fb5618350).

- [`os\path\cwk_path_get_segment_type`](../../docs/core_catalog/bindings/os.lm2#L4899)

  Gets the type of the submitted path segment.

  **Result:** Returns the type of the segment.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_segment_type(segment := input_segment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:412](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L412) · [cwalk.h:423](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_ba6c3f7205f18531).

- [`os\path\cwk_path_has_extension`](../../docs/core_catalog/bindings/os.lm2#L4851)

  Determines whether the file path has an extension.

  **Result:** Returns true if the path has an extension or false otherwise.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_has_extension(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:283](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L283) · [cwalk.h:292](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_3b21db6a7aba0a1a).

- [`os\path\path_extension`](../../docs/core_catalog/bindings/os.lm2#L5234)

  **Call shape:**

  ```lm2
  os\path\gb\path_extension(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2076](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2076)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_59646a54d139ce76).

- [`os\path\path_is_root`](../../docs/core_catalog/bindings/os.lm2#L5220)

  **Call shape:**

  ```lm2
  os\path\gb\path_is_root(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2074](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2074)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_250eecade7aaaa9f).

<a id="purpose-compose"></a>
## Joining and normalization

Joining respects a path root, while normalization simplifies its textual components.

| Arguments | Meaning and use |
| --- | --- |
| `base`, `base_directory`, `path` | For get_absolute, base supplies the base path and path supplies the path to resolve. For get_relative, base_directory is the directory relative to which the target path is expressed. normalize and is_absolute/is_relative take only path. |
| `path_a`, `path_b`, `paths` | join combines the two strings path_a and path_b; join_multiple takes a paths array terminated by a NULL pointer. Each path string is NUL-terminated. |
| `buffer`, `buffer_size` | The output buffer and its byte capacity including room for NUL. The return value is the complete result length excluding NUL; compare it with buffer_size to detect truncation. Storing the complete result requires one byte more than the returned length. |

- [`os\path\cwk_path_get_absolute`](../../docs/core_catalog/bindings/os.lm2#L4953)

  Generates an absolute path based on a base.

  **Result:** Returns the total amount of characters of the new absolute path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_absolute(base := input_base; path := input_path; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:74](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L74) · [cwalk.h:93](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_216201e0298dc98c).

- [`os\path\cwk_path_get_relative`](../../docs/core_catalog/bindings/os.lm2#L4936)

  Generates a relative path based on a base.

  **Result:** Returns the total amount of characters of the full path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_relative(base_directory := input_base_directory; path := input_path; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:96](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L96) · [cwalk.h:114](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_8bdafbb7f8f05bcb).

- [`os\path\cwk_path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L4858)

  Determine whether the path is absolute or not.

  **Result:** Returns true if the path is absolute or false otherwise.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_is_absolute(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:191](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L191) · [cwalk.h:200](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_57429dc8c975e83d).

- [`os\path\cwk_path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L4865)

  Determine whether the path is relative or not.

  **Result:** Returns true if the path is relative or false otherwise.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_is_relative(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:202](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L202) · [cwalk.h:211](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_373e6cb7184a409a).

- [`os\path\cwk_path_join`](../../docs/core_catalog/bindings/os.lm2#L4970)

  Joins two paths together.

  **Result:** Returns the total amount of characters of the full, combined path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_join(path_a := input_path_a; path_b := input_path_b; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:117](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L117) · [cwalk.h:135](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_56b69d2109e12f89).

- [`os\path\cwk_path_join_multiple`](../../docs/core_catalog/bindings/os.lm2#L5123)

  Joins multiple paths together.

  **Result:** Returns the total amount of characters of the full, combined path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_join_multiple(paths := input_paths; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:138](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L138) · [cwalk.h:156](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_981e5c75a2c15d7d).

- [`os\path\cwk_path_normalize`](../../docs/core_catalog/bindings/os.lm2#L5088)

  Creates a normalized version of the path.

  **Result:** The size which the complete normalized path has if it was not
  truncated.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_normalize(path := input_path; buffer := input_buffer; buffer_size := input_buffer_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:318](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L318) · [cwalk.h:340](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_1470bbef0221734d).

- [`os\path\path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L5210)

  **Call shape:**

  ```lm2
  os\path\gb\path_is_absolute(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2072)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c9b0aa026bb86e6c).

- [`os\path\path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L5215)

  **Call shape:**

  ```lm2
  os\path\gb\path_is_relative(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2073)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a69b55a5b09feb5f).

<a id="example-capi_1470bbef0221734d"></a>
### Call template: `os\path\cwk_path_normalize`

Normalize /a/./b/../c using Unix path rules; the result /a/c has four bytes.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        c.lmx_text_paths_cwalk_readonly_char_32b77d4d53: path
        @char: buffer
        size_t: buffer_size
        return: size_t
        run:
            return: os\path\cwk_path_normalize(path := path; buffer := buffer; buffer_size := buffer_size)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `path` | A readable NUL-terminated string /a/./b/../c. |
| `buffer` | A distinct writable destination buffer with capacity at least eight bytes. |
| `buffer_size` | `8` — Destination byte capacity, including room for a NUL terminator. |

Conditions of this example:

- Select CWK_STYLE_UNIX for this fixture, independent of the host OS, and restore the previous library path style after the isolated test.
- The bound adapter profile must admit nonoverlapping input/output regions; do not rely on upstream in-place support where the LMX bridge is stricter.
- The caller owns both buffers. The returned length excludes the terminator and reports required untruncated length even if capacity were insufficient.

The check expects the native result: `4`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| The normalized NUL-terminated path /a/c. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[47, 97, 47, 99, 0]` |

[LMX example](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2#L66) · [LMX test](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2#L87)

Test execution status: `NOT_RUN`.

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

- [`os\path\cwk_path_get_intersection`](../../docs/core_catalog/bindings/os.lm2#L4840)

  Finds common portions in two paths.

  **Result:** Returns the number of characters which are common in the base path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_intersection(path_base := input_path_base; path_other := input_path_other)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:343](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L343) · [cwalk.h:354](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_4a01ef7cfcfaeab9).

- [`os\path\cwk_path_get_style`](../../docs/core_catalog/bindings/os.lm2#L5152)

  Gets the path style configuration.

  **Result:** Returns the current path style configuration.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_get_style()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [cwalk.h:484](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L484) · [cwalk.h:492](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_825eaee5cbc088aa).

- [`os\path\cwk_path_guess_style`](../../docs/core_catalog/bindings/os.lm2#L4876)

  Guesses the path style.

  **Result:** Returns the style which is most likely used for the path.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_guess_style(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:459](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L459) · [cwalk.h:469](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_3c35b8300cc05418).

- [`os\path\cwk_path_is_separator`](../../docs/core_catalog/bindings/os.lm2#L4887)

  Checks whether the submitted pointer points to a separator.

  **Result:** Returns true if it is a separator, or false otherwise.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_is_separator(str := input_str)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:446](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L446) · [cwalk.h:457](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_670ea66024d36ce0).

- [`os\path\cwk_path_set_style`](../../docs/core_catalog/bindings/os.lm2#L4826)

  Configures which path style is used.

  **Call shape:**

  ```lm2
  os\path\cwalk\cwk_path_set_style(style := input_style)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [cwalk.h:471](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L471) · [cwalk.h:482](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_037b944d5b838ad2).

- [`os\path\path_base_name`](../../docs/core_catalog/bindings/os.lm2#L5229)

  **Call shape:**

  ```lm2
  os\path\gb\path_base_name(path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2075](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2075)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cef96ba1ccdeae90).

- [`os\path\path_get_full_name`](../../docs/core_catalog/bindings/os.lm2#L5246)

  **Call shape:**

  ```lm2
  os\path\gb\path_get_full_name(a := input_a; path := input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [gb.h:2077](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2077)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cf6a39c5d0630973).

- [`os\path\tinydir_close`](../../docs/core_catalog/bindings/os.lm2#L5343)

  **Upstream usage excerpt:**

  ```c
                  }
                  printf("\n");
          }

  bail:
          tinydir_close(&dir);
          return 0;
  }
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: Доступный локальный путь/каталог; программа только читает сведения о файлах.

  Source: [tinydir.h:242](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L242) · [random_access_sample.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_2585a83e8ccbd515).

- [`os\path\tinydir_file_open`](../../docs/core_catalog/bindings/os.lm2#L5325)

  **Upstream usage excerpt:**

  ```c
  if (argc != 2)
  {
          fprintf(stderr, "Usage: test filename\n");
          return 1;
  }
  if (tinydir_file_open(&file, argv[1]) == -1)
  {
          perror("Error opening file");
          return 1;
  }
  printf("Path: %s\nName: %s\nExtension: %s\nIs dir? %s\nIs regular file? %s\n",
             file.path, file.name, file.extension,
             file.is_dir?"yes":"no", file.is_reg?"yes":"no");
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: Доступный локальный путь/каталог; программа только читает сведения о файлах.

  Source: [tinydir.h:254](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L254) · [file_open_sample.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/file_open_sample.c#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_e12a950a0a52ddda).

- [`os\path\tinydir_next`](../../docs/core_catalog/bindings/os.lm2#L5335)

  **Upstream usage excerpt:**

  ```c
                  {
                          printf("/");
                  }
                  printf("\n");

                  if (tinydir_next(&dir) == -1)
                  {
                          perror("Error getting next file");
                          goto bail;
                  }
          }

  bail:
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: Доступный локальный путь/каталог; программа только читает сведения о файлах.

  Source: [tinydir.h:245](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L245) · [iterate_sample.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_9bd6fd5a2929cd21).

- [`os\path\tinydir_open`](../../docs/core_catalog/bindings/os.lm2#L5295)

  declarations

  **Upstream usage excerpt:**

  ```c
  #include <tinydir.h>

  int main(void)
  {
          tinydir_dir dir;
          if (tinydir_open(&dir, ".") == -1)
          {
                  perror("Error opening file");
                  goto bail;
          }

          while (dir.has_next)
          {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: Доступный локальный путь/каталог; программа только читает сведения о файлах.

  Source: [tinydir.h:235](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L235) · [tinydir.h:238](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_a1cfc64ca51a6dae).

- [`os\path\tinydir_open_sorted`](../../docs/core_catalog/bindings/os.lm2#L5301)

  **Upstream usage excerpt:**

  ```c

  int main(int argc, char *argv[])
  {
          tinydir_dir dir;
          size_t i;
          if (tinydir_open_sorted(&dir, argc >= 2 ? argv[1] : ".") == -1)
          {
                  perror("Error opening file");
                  goto bail;
          }

          for (i = 0; i < dir.n_files; i++)
          {
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: Доступный локальный путь/каталог; программа только читает сведения о файлах.

  Source: [tinydir.h:240](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L240) · [random_access_sample.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_01d45144eb37c616).

- [`os\path\tinydir_open_subdir_n`](../../docs/core_catalog/bindings/os.lm2#L5313)

  **Call shape:**

  ```lm2
  os\path\tinydir\tinydir_open_subdir_n(dir := input_dir; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [tinydir.h:251](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_816347a61128c803).

- [`os\path\tinydir_readfile`](../../docs/core_catalog/bindings/os.lm2#L5268)

  **Upstream usage excerpt:**

  ```c
  }

  while (dir.has_next)
  {
          tinydir_file file;
          if (tinydir_readfile(&dir, &file) == -1)
          {
                  perror("Error getting file");
                  goto bail;
          }

          printf("%s", file.name);
          if (file.is_dir)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: Доступный локальный путь/каталог; программа только читает сведения о файлах.

  Source: [tinydir.h:247](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L247) · [iterate_sample.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_9bd92f3e865d3c91).

- [`os\path\tinydir_readfile_n`](../../docs/core_catalog/bindings/os.lm2#L5282)

  **Upstream usage excerpt:**

  ```c
  }

  for (i = 0; i < dir.n_files; i++)
  {
          tinydir_file file;
          if (tinydir_readfile_n(&dir, &file, i) == -1)
          {
                  perror("Error getting file");
                  goto bail;
          }

          printf("%s", file.name);
          if (file.is_dir)
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: BSD-2-Clause. Execution: NOT_RUN. Source prerequisites: Доступный локальный путь/каталог; программа только читает сведения о файлах.

  Source: [tinydir.h:249](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L249) · [random_access_sample.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_07a7326bf829b13b).

- [`os\path\wai_getExecutablePath`](../../docs/core_catalog/bindings/os.lm2#L5373)

  **Upstream usage excerpt:**

  ```c
  char* path = NULL;
  int length, dirname_length;

  printf("library loaded\n");

  length = wai_getExecutablePath(NULL, 0, &dirname_length);
  if (length > 0)
  {
    path = (char*)malloc(length + 1);
    wai_getExecutablePath(path, length, &dirname_length);
    path[length] = '\0';

    printf("executable path: %s\n", path);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  Source: [whereami.h:41](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L41) · [library.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_whereami.md#method-capi_5f8b741ff264264e).

- [`os\path\wai_getModulePath`](../../docs/core_catalog/bindings/os.lm2#L5380)

  **Upstream usage excerpt:**

  ```c
    printf("  dirname: %s\n", path);
    printf("  basename: %s\n", path + dirname_length + 1);
    free(path);
  }

  length = wai_getModulePath(NULL, 0, &dirname_length);
  if (length > 0)
  {
    path = (char*)malloc(length + 1);
    wai_getModulePath(path, length, &dirname_length);
    path[length] = '\0';

    printf("module path: %s\n", path);
  ```

  Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

  Source: [whereami.h:63](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L63) · [library.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_whereami.md#method-capi_41dbd56714810e95).

<a id="example-capi_5f8b741ff264264e"></a>
### Call template: `os\path\wai_getExecutablePath`

Probe the exact executable-path byte length without writing a destination buffer.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @char: out
        int: capacity
        @int: dirname_length
        return: int
        run:
            return: os\path\wai_getExecutablePath(out := out; capacity := capacity; dirname_length := dirname_length)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `out` | Admitted null char pointer; this is the documented length-probe form. |
| `capacity` | `0` — No destination buffer is supplied. |
| `dirname_length` | Admitted null int pointer; the dirname length is not requested. |

Conditions of this example:

- The host fixture supplies the independently known executable-path byte length as a positive int.
- Use an explicitly supported native host; this operation cannot be made OS-independent.

The check expects the native result: `expectedPathLength`.

`expectedPathLength`: Byte length of the exact executable path recorded independently by the host test harness; excludes NUL. Reject negative or zero expectations.

[LMX example](../../docs/core_catalog/bindings/extras_whereami.help.lm2#L56) · [LMX test](../../docs/core_catalog/bindings/extras_whereami.help.lm2#L73)

Test execution status: `NOT_RUN`.

<a id="example-capi_a1cfc64ca51a6dae"></a>
### Call template: `os\path\tinydir_open`

Reject the empty directory path with return value -1.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @c.tinydir_dir: dir
        c.lmx_systems_tinydir_readonly_char_aecdf12d32: path
        return: int
        run:
            return: os\path\tinydir_open(dir := dir; path := path)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `dir` | An admitted writable tinydir_dir object; this invalid-path branch does not initialize or allocate its directory handle. |
| `path` | `""` — A readable empty NUL-terminated path. |

Conditions of this example:

- No directory is opened on this branch. The fixture owns the output object and should not treat the failed call as a successfully opened iterator.

The check expects the native result: `-1`.

[LMX example](../../docs/core_catalog/bindings/systems_tinydir.help.lm2#L51) · [LMX test](../../docs/core_catalog/bindings/systems_tinydir.help.lm2#L65)

Test execution status: `NOT_RUN`.
