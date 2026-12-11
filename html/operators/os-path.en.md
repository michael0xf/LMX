# Filesystem paths

Filesystem paths — the cwalk, gb, tinydir and whereami libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `os\path`.

A path can be split into a root, directory and name, joined with another part or normalized. Transforming a path string and reading filesystem state are separate operations; the latter accesses an actual file or directory.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L6423) | Memory, strings, containers, files and system services. |
| whereami | [Help](../../docs/core_catalog/bindings/extras_whereami.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_whereami.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L6632) | Discover the current executable or module path using the selected host implementation. |
| tinydir | [Help](../../docs/core_catalog/bindings/systems_tinydir.help.lm2) · [Example](../../docs/core_catalog/bindings/help/systems_tinydir.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L6499) | Directory traversal and file-property queries. |
| cwalk | [Help](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2) · [Example](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#example) | [Adapters](../../docs/core_catalog/bindings/os.lm2#L5999) | Filesystem-independent path manipulation handles roots, separators and dot segments without opening files. |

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

- [`os\path\cwk_path_change_basename`](../../docs/core_catalog/bindings/os.lm2#L6196)

  Changes the basename of a file path.

  **Result:** Returns the size which the complete new path would have if it was
  not truncated.

  **Call shape [`cwk_path_change_basename`](../../docs/core_catalog/bindings/os.lm2#L6196):**

  ```lm2
  os\path\cwalk\cwk_path_change_basename(input_path input_new_basename input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function changes the basename of a file path. This function will not
  write out more than the specified buffer can contain. However, the
  generated string is always null-terminated - even if not the whole path is
  written out. The function returns the total number of characters the
  complete buffer would have, even if it was not written out completely. The
  path may be the same memory address as the buffer.

  </details>

  **C implementation:** [cwalk.c:972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-972)

  Source: [cwalk.h:231](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L231) · [cwalk.h:249](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L249)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_69c121dbf7dbe341).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_change_basename](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L249)

- [`os\path\cwk_path_change_extension`](../../docs/core_catalog/bindings/os.lm2#L6213)

  Changes the extension of a file path.

  **Result:** Returns the total size which the output would have if it was not
  truncated.

  **Call shape [`cwk_path_change_extension`](../../docs/core_catalog/bindings/os.lm2#L6213):**

  ```lm2
  os\path\cwalk\cwk_path_change_extension(input_path input_new_extension input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function changes the extension of a file name. The function will
  append an extension if the basename does not have an extension, or use the
  extension as a basename if the path does not have a basename. This function
  will not write out more than the specified buffer can contain. However, the
  generated string is always null-terminated - even if not the whole path is
  written out. The function returns the total number of characters the
  complete buffer would have, even if it was not written out completely. The
  path may be the same memory address as the buffer.

  </details>

  **C implementation:** [cwalk.c:1075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1075)

  Source: [cwalk.h:294](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L294) · [cwalk.h:315](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L315)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_a8bd7373d7c02b53).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_change_extension](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L315)

  <a id="scenario-data_path_extension"></a>
  **Change an output file extension**

  Derive an output filename by replacing the input extension. Retrieve the new extension separately to check it without parsing the path by hand.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/os.lm2"
  include: "../bindings/extensions/cwalk.lm2"

  PathExtension:
      return: int
      run:
          []char: sourcePath "archive/report.csv\0"
          []char: newExtension ".json\0"
          @char: output Standard\malloc(128)
          const_char_ptr: extension 0
          size_t: length 0
          Standard\assert(output != 0)
          os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
          Standard\assert(os\path\cwk_path_change_extension(@sourcePath[0], @newExtension[0], output, 128) < 128)
          Standard\assert(Standard\strcmp(output, "archive/report.json") = 0)
          Standard\assert(os\path\cwk_path_get_extension(output, @extension, @length))
          Standard\assert(length = 5 && Standard\memcmp(extension, ".json", length) = 0)
          Standard\puts(output)
          Standard\free(output)
          return: 0
  ```

  archive/report.csv becomes archive/report.json; the extension is .json, five bytes long. It refers into the output buffer and is not freed separately.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_extension.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_extension.lm3&lang=en&ref=main#line-1)

- [`os\path\cwk_path_change_root`](../../docs/core_catalog/bindings/os.lm2#L6230)

  Changes the root of a path.

  **Result:** Returns the total amount of characters of the new path.

  **Call shape [`cwk_path_change_root`](../../docs/core_catalog/bindings/os.lm2#L6230):**

  ```lm2
  os\path\cwalk\cwk_path_change_root(input_path input_new_root input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function changes the root of a path. It does not normalize the result.
  The result will be written to a buffer, which might be truncated if the
  buffer is not large enough to hold the full path. However, the truncated
  result will always be null-terminated. The returned value is the amount of
  characters which the resulting path would take if it was not truncated
  (excluding the null-terminating character).

  </details>

  **C implementation:** [cwalk.c:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-895)

  Source: [cwalk.h:171](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L171) · [cwalk.h:188](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L188)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_723ee1a29966d7d8).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_change_root](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L188)

- [`os\path\cwk_path_change_segment`](../../docs/core_catalog/bindings/os.lm2#L6321)

  Changes the content of a segment.

  **Result:** Returns the total size which would have been written if the output
  was not truncated.

  **Call shape [`cwk_path_change_segment`](../../docs/core_catalog/bindings/os.lm2#L6321):**

  ```lm2
  os\path\cwalk\cwk_path_change_segment(input_segment input_value input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function overrides the content of a segment to the submitted value and
  outputs the whole new path to the submitted buffer. The result might
  require less or more space than before if the new value length differs from
  the original length. The output is truncated if the new path is larger than
  the submitted buffer size, but it is always null-terminated. The source of
  the segment and the submitted buffer may be the same.

  </details>

  **C implementation:** [cwalk.c:1361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1361)

  Source: [cwalk.h:426](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L426) · [cwalk.h:443](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L443)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_8ee943a741172dff).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_change_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L443)

- [`os\path\cwk_path_get_basename`](../../docs/core_catalog/bindings/os.lm2#L6112)

  Gets the basename of a file path.

  **Call shape [`cwk_path_get_basename`](../../docs/core_catalog/bindings/os.lm2#L6112):**

  ```lm2
  os\path\cwalk\cwk_path_get_basename(input_path input_basename input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function gets the basename of a file path. A pointer to the beginning
  of the basename will be returned through the basename parameter. This
  pointer will be positioned on the first letter after the separator. The
  length of the file path will be returned through the length parameter. The
  length will be set to zero and the basename to NULL if there is no basename
  available.

  </details>

  **C implementation:** [cwalk.c:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-947)

  Source: [cwalk.h:213](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L213) · [cwalk.h:228](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_f6ccd4486c2de713).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_basename](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L228)

- [`os\path\cwk_path_get_dirname`](../../docs/core_catalog/bindings/os.lm2#L6274)

  Gets the dirname of a file path.

  **Call shape [`cwk_path_get_dirname`](../../docs/core_catalog/bindings/os.lm2#L6274):**

  ```lm2
  os\path\cwalk\cwk_path_get_dirname(input_path input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function determines the dirname of a file path and returns the length
  up to which character is considered to be part of it. If no dirname is
  found, the length will be set to zero. The beginning of the dirname is
  always equal to the submitted path pointer.

  </details>

  **C implementation:** [cwalk.c:1021](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1021)

  Source: [cwalk.h:252](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L252) · [cwalk.h:263](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L263)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_1c7dbb91c503421f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_dirname](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L263)

- [`os\path\cwk_path_get_extension`](../../docs/core_catalog/bindings/os.lm2#L6127)

  Gets the extension of a file path.

  **Result:** Returns true if an extension is found or false otherwise.

  **Call shape [`cwk_path_get_extension`](../../docs/core_catalog/bindings/os.lm2#L6127):**

  ```lm2
  os\path\cwalk\cwk_path_get_extension(input_path input_extension input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function extracts the extension portion of a file path. A pointer to
  the beginning of the extension will be returned through the extension
  parameter if an extension is found and true is returned. This pointer will
  be positioned on the dot. The length of the extension name will be returned
  through the length parameter. If no extension is found both parameters
  won't be touched and false will be returned.

  </details>

  **C implementation:** [cwalk.c:1038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1038)

  Source: [cwalk.h:265](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L265) · [cwalk.h:280](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L280)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_490390dac14bebc0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_extension](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L280)

- [`os\path\cwk_path_get_first_segment`](../../docs/core_catalog/bindings/os.lm2#L6295)

  Gets the first segment of a path.

  **Result:** Returns true if there is a segment or false if there is none.

  **Call shape [`cwk_path_get_first_segment`](../../docs/core_catalog/bindings/os.lm2#L6295):**

  ```lm2
  os\path\cwalk\cwk_path_get_first_segment(input_path input_segment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function finds the first segment of a path. The position of the
  segment is set to the first character after the separator, and the length
  counts all characters until the next separator (excluding the separator).

  </details>

  **C implementation:** [cwalk.c:1227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1227)

  Source: [cwalk.h:357](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L357) · [cwalk.h:368](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L368)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_a3ed9c04ac6e8da5).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_first_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L368)

- [`os\path\cwk_path_get_last_segment`](../../docs/core_catalog/bindings/os.lm2#L6303)

  Gets the last segment of the path.

  **Result:** Returns true if there is a segment or false if there is none.

  **Call shape [`cwk_path_get_last_segment`](../../docs/core_catalog/bindings/os.lm2#L6303):**

  ```lm2
  os\path\cwalk\cwk_path_get_last_segment(input_path input_segment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function gets the last segment of a path. This function may return
  false if the path doesn't contain any segments, in which case the submitted
  segment parameter is not modified. The position of the segment is set to
  the first character after the separator, and the length counts all
  characters until the end of the path (excluding the separator).

  </details>

  **C implementation:** [cwalk.c:1242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1242)

  Source: [cwalk.h:371](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L371) · [cwalk.h:384](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L384)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_d21933e8977a4e19).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_last_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L384)

- [`os\path\cwk_path_get_next_segment`](../../docs/core_catalog/bindings/os.lm2#L6356)

  Advances to the next segment.

  **Result:** Returns true if another segment was found or false otherwise.

  **Call shape [`cwk_path_get_next_segment`](../../docs/core_catalog/bindings/os.lm2#L6356):**

  ```lm2
  os\path\cwalk\cwk_path_get_next_segment(input_segment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function advances the current segment to the next segment. If there
  are no more segments left, the submitted segment structure will stay
  unchanged and false is returned.

  </details>

  **C implementation:** [cwalk.c:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1261)

  Source: [cwalk.h:387](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L387) · [cwalk.h:397](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L397)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_6cdac48814727d0f).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_next_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L397)

- [`os\path\cwk_path_get_previous_segment`](../../docs/core_catalog/bindings/os.lm2#L6363)

  Moves to the previous segment.

  **Result:** Returns true if there is a segment before this one or false
  otherwise.

  **Call shape [`cwk_path_get_previous_segment`](../../docs/core_catalog/bindings/os.lm2#L6363):**

  ```lm2
  os\path\cwalk\cwk_path_get_previous_segment(input_segment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function moves the current segment to the previous segment. If the
  current segment is the first one, the submitted segment structure will stay
  unchanged and false is returned.

  </details>

  **C implementation:** [cwalk.c:1299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1299)

  Source: [cwalk.h:399](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L399) · [cwalk.h:410](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_a367a53e0140b6f9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_previous_segment](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L410)

- [`os\path\cwk_path_get_root`](../../docs/core_catalog/bindings/os.lm2#L6281)

  Determines the root of a path.

  **Call shape [`cwk_path_get_root`](../../docs/core_catalog/bindings/os.lm2#L6281):**

  ```lm2
  os\path\cwalk\cwk_path_get_root(input_path input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function determines the root of a path by finding its length. The
  root always starts at the submitted path. If the path has no root, the
  length will be set to zero.

  </details>

  **C implementation:** [cwalk.c:884](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-884)

  Source: [cwalk.h:159](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L159) · [cwalk.h:169](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L169)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_ca73545fb5618350).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_root](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L169)

- [`os\path\cwk_path_get_segment_type`](../../docs/core_catalog/bindings/os.lm2#L6344)

  Gets the type of the submitted path segment.

  **Result:** Returns the type of the segment.

  **Call shape [`cwk_path_get_segment_type`](../../docs/core_catalog/bindings/os.lm2#L6344):**

  ```lm2
  os\path\cwalk\cwk_path_get_segment_type(input_segment)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function inspects the contents of the segment and determines the type
  of it. Currently, there are three types CWK_NORMAL, CWK_CURRENT and
  CWK_BACK. A CWK_NORMAL segment is a normal folder or file entry. A
  CWK_CURRENT is a "./" and a CWK_BACK a "../" segment.

  </details>

  **C implementation:** [cwalk.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1330)

  Source: [cwalk.h:412](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L412) · [cwalk.h:423](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L423)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_ba6c3f7205f18531).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_segment_type](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L423)

- [`os\path\cwk_path_has_extension`](../../docs/core_catalog/bindings/os.lm2#L6033)

  Determines whether the file path has an extension.

  **Result:** Returns true if the path has an extension or false otherwise.

  **Call shape [`cwk_path_has_extension`](../../docs/core_catalog/bindings/os.lm2#L6033):**

  ```lm2
  os\path\cwalk\cwk_path_has_extension(input_path)
  ```

  <a id="worked-capi_3b21db6a7aba0a1a"></a>
  **LMX example · `cwk_path_has_extension`**

  Record the answer from `cwk_path_has_extension` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag os\path\cwalk\cwk_path_has_extension(path)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function determines whether the submitted file path has an extension.
  This will evaluate to true if the last segment of the path contains a dot.

  </details>

  **C implementation:** [cwalk.c:1066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1066)

  Source: [cwalk.h:283](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L283) · [cwalk.h:292](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L292)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_3b21db6a7aba0a1a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_has_extension](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L292)

- [`os\path\path_extension`](../../docs/core_catalog/bindings/os.lm2#L6446)

  **Call shape [`gb_path_extension`](../../docs/core_catalog/bindings/os.lm2#L6446):**

  ```lm2
  os\path\gb\path_extension(input_path)
  ```

  **Implementation in header:** [gb.h:8107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8107)

  Source: [gb.h:2076](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2076)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_59646a54d139ce76).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_extension](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2076)

- [`os\path\path_is_root`](../../docs/core_catalog/bindings/os.lm2#L6465)

  **Call shape [`gb_path_is_root`](../../docs/core_catalog/bindings/os.lm2#L6465):**

  ```lm2
  os\path\gb\path_is_root(input_path)
  ```

  **Implementation in header:** [gb.h:8089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8089)

  Source: [gb.h:2074](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2074)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_250eecade7aaaa9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_is_root](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2074)

<a id="purpose-compose"></a>
## Joining and normalization

Joining respects a path root, while normalization simplifies its textual components.

| Arguments | Meaning and use |
| --- | --- |
| `base`, `base_directory`, `path` | For get_absolute, base supplies the base path and path supplies the path to resolve. For get_relative, base_directory is the directory relative to which the target path is expressed. normalize and is_absolute/is_relative take only path. |
| `path_a`, `path_b`, `paths` | join combines the two strings path_a and path_b; join_multiple takes a paths array terminated by a NULL pointer. Each path string is NUL-terminated. |
| `buffer`, `buffer_size` | The output buffer and its byte capacity including room for NUL. The return value is the complete result length excluding NUL; compare it with buffer_size to detect truncation. Storing the complete result requires one byte more than the returned length. |

- [`os\path\cwk_path_get_absolute`](../../docs/core_catalog/bindings/os.lm2#L6162)

  Generates an absolute path based on a base.

  **Result:** Returns the total amount of characters of the new absolute path.

  **Call shape [`cwk_path_get_absolute`](../../docs/core_catalog/bindings/os.lm2#L6162):**

  ```lm2
  os\path\cwalk\cwk_path_get_absolute(input_base input_path input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates an absolute path based on a base path and another
  path. It is guaranteed to return an absolute path. If the second submitted
  path is absolute, it will override the base path. The result will be
  written to a buffer, which might be truncated if the buffer is not large
  enough to hold the full path. However, the truncated result will always be
  null-terminated. The returned value is the amount of characters which the
  resulting path would take if it was not truncated (excluding the
  null-terminating character).

  </details>

  **C implementation:** [cwalk.c:681](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-681)

  Source: [cwalk.h:74](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L74) · [cwalk.h:93](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_216201e0298dc98c).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_absolute](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L93)

- [`os\path\cwk_path_get_relative`](../../docs/core_catalog/bindings/os.lm2#L6145)

  Generates a relative path based on a base.

  **Result:** Returns the total amount of characters of the full path.

  **Call shape [`cwk_path_get_relative`](../../docs/core_catalog/bindings/os.lm2#L6145):**

  ```lm2
  os\path\cwalk\cwk_path_get_relative(input_base_directory input_path input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates a relative path based on a base path and another
  path. It determines how to get to the submitted path, starting from the
  base directory. The result will be written to a buffer, which might be
  truncated if the buffer is not large enough to hold the full path. However,
  the truncated result will always be null-terminated. The returned value is
  the amount of characters which the resulting path would take if it was not
  truncated (excluding the null-terminating character).

  </details>

  **C implementation:** [cwalk.c:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-753)

  Source: [cwalk.h:96](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L96) · [cwalk.h:114](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L114)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_8bdafbb7f8f05bcb).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_relative](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L114)

  <a id="scenario-data_path_relative"></a>
  **Construct a relative link**

  Find the path from a page directory to an image in a sibling directory. Resolve that relative link back to an absolute path to verify its base directory.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/os.lm2"
  include: "../bindings/extensions/cwalk.lm2"

  PathRelative:
      return: int
      run:
          []char: basePath "/srv/site/pages\0"
          []char: imagePath "/srv/site/assets/logo.svg\0"
          @char: relative Standard\malloc(128)
          @char: restored Standard\malloc(128)
          Standard\assert(relative != 0 && restored != 0)
          os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
          Standard\assert(os\path\cwk_path_get_relative(@basePath[0], @imagePath[0], relative, 128) < 128)
          Standard\assert(Standard\strcmp(relative, "../assets/logo.svg") = 0)
          Standard\assert(os\path\cwk_path_get_absolute(@basePath[0], relative, restored, 128) < 128)
          Standard\assert(Standard\strcmp(restored, "/srv/site/assets/logo.svg") = 0)
          Standard\assert(Standard\strcmp(relative "../assets/logo.svg") = 0)
          Standard\puts("link: ../assets/logo.svg")
          Standard\free(restored)
          Standard\free(relative)
          return: 0
  ```

  The link from /srv/site/pages is ../assets/logo.svg. Resolving it against the page directory restores /srv/site/assets/logo.svg.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_relative.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_relative.lm3&lang=en&ref=main#line-1)

- [`os\path\cwk_path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L6040)

  Determine whether the path is absolute or not.

  **Result:** Returns true if the path is absolute or false otherwise.

  **Call shape [`cwk_path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L6040):**

  ```lm2
  os\path\cwalk\cwk_path_is_absolute(input_path)
  ```

  <a id="worked-capi_57429dc8c975e83d"></a>
  **LMX example · `cwk_path_is_absolute`**

  Record the answer from `cwk_path_is_absolute` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag os\path\cwalk\cwk_path_is_absolute(path)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function checks whether the path is an absolute path or not. A path is
  considered to be absolute if the root ends with a separator.

  </details>

  **C implementation:** [cwalk.c:929](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-929)

  Source: [cwalk.h:191](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L191) · [cwalk.h:200](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L200)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_57429dc8c975e83d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_is_absolute](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L200)

- [`os\path\cwk_path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L6047)

  Determine whether the path is relative or not.

  **Result:** Returns true if the path is relative or false otherwise.

  **Call shape [`cwk_path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L6047):**

  ```lm2
  os\path\cwalk\cwk_path_is_relative(input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function checks whether the path is a relative path or not. A path is
  considered to be relative if the root does not end with a separator.

  </details>

  **C implementation:** [cwalk.c:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-941)

  Source: [cwalk.h:202](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L202) · [cwalk.h:211](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L211)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_373e6cb7184a409a).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_is_relative](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L211)

- [`os\path\cwk_path_join`](../../docs/core_catalog/bindings/os.lm2#L6179)

  Joins two paths together.

  **Result:** Returns the total amount of characters of the full, combined path.

  **Call shape [`cwk_path_join`](../../docs/core_catalog/bindings/os.lm2#L6179):**

  ```lm2
  os\path\cwalk\cwk_path_join(input_path_a input_path_b input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates a new path by combining the two submitted paths. It
  will remove double separators, and unlike cwk_path_get_absolute it permits
  the use of two relative paths to combine. The result will be written to a
  buffer, which might be truncated if the buffer is not large enough to hold
  the full path. However, the truncated result will always be
  null-terminated. The returned value is the amount of characters which the
  resulting path would take if it was not truncated (excluding the
  null-terminating character).

  </details>

  **C implementation:** [cwalk.c:860](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-860)

  Source: [cwalk.h:117](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L117) · [cwalk.h:135](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_56b69d2109e12f89).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_join](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L135)

- [`os\path\cwk_path_join_multiple`](../../docs/core_catalog/bindings/os.lm2#L6246)

  Joins multiple paths together.

  **Result:** Returns the total amount of characters of the full, combined path.

  **Call shape [`cwk_path_join_multiple`](../../docs/core_catalog/bindings/os.lm2#L6246):**

  ```lm2
  os\path\cwalk\cwk_path_join_multiple(input_paths input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function generates a new path by joining multiple paths together. It
  will remove double separators, and unlike cwk_path_get_absolute it permits
  the use of multiple relative paths to combine. The last path of the
  submitted string array must be set to NULL. The result will be written to a
  buffer, which might be truncated if the buffer is not large enough to hold
  the full path. However, the truncated result will always be
  null-terminated. The returned value is the amount of characters which the
  resulting path would take if it was not truncated (excluding the
  null-terminating character).

  </details>

  **C implementation:** [cwalk.c:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-876)

  Source: [cwalk.h:138](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L138) · [cwalk.h:156](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_981e5c75a2c15d7d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_join_multiple](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L156)

- [`os\path\cwk_path_normalize`](../../docs/core_catalog/bindings/os.lm2#L6262)

  Creates a normalized version of the path.

  **Result:** The size which the complete normalized path has if it was not
  truncated.

  **Call shape [`cwk_path_normalize`](../../docs/core_catalog/bindings/os.lm2#L6262):**

  ```lm2
  os\path\cwalk\cwk_path_normalize(input_path input_buffer input_buffer_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function creates a normalized version of the path within the specified
  buffer. This function will not write out more than the specified buffer can
  contain. However, the generated string is always null-terminated - even if
  not the whole path is written out. The function returns the total number of
  characters the complete buffer would have, even if it was not written out
  completely. The path may be the same memory address as the buffer.

  The following will be true for the normalized path:
  1) "../" will be resolved.
  2) "./" will be removed.
  3) double separators will be fixed with a single separator.
  4) separator suffixes will be removed.

  </details>

  **C implementation:** [cwalk.c:1146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1146)

  Source: [cwalk.h:318](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L318) · [cwalk.h:340](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L340)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_1470bbef0221734d).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_normalize](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L340)

  <a id="scenario-data_path_normalize"></a>
  **Normalize a path**

  Select Unix separators and remove the current-directory and parent-directory segments. This is a string operation and does not require the file to exist.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/os.lm2"
  include: "../bindings/extensions/cwalk.lm2"

  PathNormalize:
      return: int
      run:
          []char: sourcePath "/home/ana/./notes/../report.txt\0"
          @char: normalized Standard\malloc(128)
          Standard\assert(normalized != 0)
          os\path\cwk_path_set_style(CwalkNative\CWK_STYLE_UNIX())
          size_t: length os\path\cwk_path_normalize(@sourcePath[0], normalized, 128)
          Standard\assert(length < 128 && length = Standard\strlen(normalized))
          Standard\assert(Standard\strcmp(normalized, "/home/ana/report.txt") = 0)
          Standard\puts(normalized)
          Standard\free(normalized)
          return: 0
  ```

  /home/ana/./notes/../report.txt becomes /home/ana/report.txt. Check the result length and release the buffer.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_normalize.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fdata_path_normalize.lm3&lang=en&ref=main#line-1)

- [`os\path\path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L6455)

  **Call shape [`gb_path_is_absolute`](../../docs/core_catalog/bindings/os.lm2#L6455):**

  ```lm2
  os\path\gb\path_is_absolute(input_path)
  ```

  **Implementation in header:** [gb.h:8074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8074)

  Source: [gb.h:2072](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2072)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c9b0aa026bb86e6c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_is_absolute](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2072)

- [`os\path\path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L6460)

  **Call shape [`gb_path_is_relative`](../../docs/core_catalog/bindings/os.lm2#L6460):**

  ```lm2
  os\path\gb\path_is_relative(input_path)
  ```

  **Implementation in header:** [gb.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8087)

  Source: [gb.h:2073](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2073)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a69b55a5b09feb5f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_is_relative](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2073)

<a id="example-capi_1470bbef0221734d"></a>
### LMX example · `cwk_path_normalize`

Use Unix path rules. Provide C string `/a/./b/../c` and a separate eight-byte output buffer.

```lm2
SimplifyPath:
    const_char_ptr: path
    @char: buffer
    return: size_t
    run:
        size_t: capacity 8
        return: os\path\cwalk\cwk_path_normalize(path buffer capacity)
```

The dot keeps the current directory and `..` cancels the step into `b`. The result `/a/c` has length 4 excluding its terminator.

[`cwk_path_normalize`](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_1470bbef0221734d) · [Reference inputs](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2#L67) · [Call check](../../docs/core_catalog/bindings/text_paths_cwalk.help.lm2#L88)

**Practical examples**

- [Change an output file extension](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#scenario-data_path_extension)
- [Normalize a path](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#scenario-data_path_normalize)
- [Construct a relative link](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#scenario-data_path_relative)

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

- [`os\path\cwk_path_get_intersection`](../../docs/core_catalog/bindings/os.lm2#L6011)

  Finds common portions in two paths.

  **Result:** Returns the number of characters which are common in the base path.

  **Call shape [`cwk_path_get_intersection`](../../docs/core_catalog/bindings/os.lm2#L6011):**

  ```lm2
  os\path\cwalk\cwk_path_get_intersection(input_path_base input_path_other)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function finds common portions in two paths and returns the number
  characters from the beginning of the base path which are equal to the other
  path.

  </details>

  **C implementation:** [cwalk.c:1158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1158)

  Source: [cwalk.h:343](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L343) · [cwalk.h:354](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_4a01ef7cfcfaeab9).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_intersection](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L354)

- [`os\path\cwk_path_get_style`](../../docs/core_catalog/bindings/os.lm2#L6332)

  Gets the path style configuration.

  **Result:** Returns the current path style configuration.

  **Call shape [`cwk_path_get_style`](../../docs/core_catalog/bindings/os.lm2#L6332):**

  ```lm2
  os\path\cwalk\cwk_path_get_style()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function gets the style configuration which is currently used for the
  paths. This configuration determines how paths are parsed and generated.

  </details>

  **C implementation:** [cwalk.c:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1475)

  Source: [cwalk.h:484](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L484) · [cwalk.h:492](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L492)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_825eaee5cbc088aa).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_get_style](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L492)

- [`os\path\cwk_path_guess_style`](../../docs/core_catalog/bindings/os.lm2#L6022)

  Guesses the path style.

  **Result:** Returns the style which is most likely used for the path.

  **Call shape [`cwk_path_guess_style`](../../docs/core_catalog/bindings/os.lm2#L6022):**

  ```lm2
  os\path\cwalk\cwk_path_guess_style(input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function guesses the path style based on a submitted path-string. The
  guessing will look at the root and the type of slashes contained in the
  path and return the style which is more likely used in the path.

  </details>

  **C implementation:** [cwalk.c:1414](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1414)

  Source: [cwalk.h:459](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L459) · [cwalk.h:469](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L469)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_3c35b8300cc05418).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_guess_style](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L469)

- [`os\path\cwk_path_is_separator`](../../docs/core_catalog/bindings/os.lm2#L6058)

  Checks whether the submitted pointer points to a separator.

  **Result:** Returns true if it is a separator, or false otherwise.

  **Call shape [`cwk_path_is_separator`](../../docs/core_catalog/bindings/os.lm2#L6058):**

  ```lm2
  os\path\cwalk\cwk_path_is_separator(input_str)
  ```

  <a id="worked-capi_670ea66024d36ce0"></a>
  **LMX example · `cwk_path_is_separator`**

  Record the answer from `cwk_path_is_separator` and count true results.

  ```lm2
  int: matches 0
  native_bool: flag os\path\cwalk\cwk_path_is_separator(str)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function simply checks whether the submitted pointer points to a
  separator, which has to be null-terminated (but not necessarily after the
  separator). The function will return true if it is a separator, or false
  otherwise.

  </details>

  **C implementation:** [cwalk.c:1344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1344)

  Source: [cwalk.h:446](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L446) · [cwalk.h:457](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L457)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_670ea66024d36ce0).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_is_separator](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L457)

- [`os\path\cwk_path_set_style`](../../docs/core_catalog/bindings/os.lm2#L6088)

  Configures which path style is used.

  **Call shape [`cwk_path_set_style`](../../docs/core_catalog/bindings/os.lm2#L6088):**

  ```lm2
  os\path\cwalk\cwk_path_set_style(input_style)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function configures which path style is used. The following styles are
  currently supported.

  CWK_STYLE_WINDOWS: Use backslashes as a separator and volume for the root.
  CWK_STYLE_UNIX: Use slashes as a separator and a slash for the root.

  </details>

  **C implementation:** [cwalk.c:1467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcwalk%2Fsrc%2Fcwalk.c&lang=en#line-1467)

  Source: [cwalk.h:471](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L471) · [cwalk.h:482](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L482)

  [Full method reference](../../docs/core_catalog/bindings/help/text_paths_cwalk.md#method-capi_037b944d5b838ad2).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Repository: cwalk: cwk_path_set_style](https://github.com/likle/cwalk/blob/f45a23a13abf39d94b347d7c83810eca26a5a8d0/include/cwalk.h#L482)

- [`os\path\path_base_name`](../../docs/core_catalog/bindings/os.lm2#L6441)

  **Call shape [`gb_path_base_name`](../../docs/core_catalog/bindings/os.lm2#L6441):**

  ```lm2
  os\path\gb\path_base_name(input_path)
  ```

  **Implementation in header:** [gb.h:8100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8100)

  Source: [gb.h:2075](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2075)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cef96ba1ccdeae90).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_base_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2075)

- [`os\path\path_get_full_name`](../../docs/core_catalog/bindings/os.lm2#L6487)

  **Call shape [`gb_path_get_full_name`](../../docs/core_catalog/bindings/os.lm2#L6487):**

  ```lm2
  os\path\gb\path_get_full_name(input_a input_path)
  ```

  **Implementation in header:** [gb.h:8120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8120)

  Source: [gb.h:2077](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2077)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_cf6a39c5d0630973).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_path_get_full_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2077)

- [`os\path\tinydir_close`](../../docs/core_catalog/bindings/os.lm2#L6594)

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

  Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

  **Call shape [`tinydir_close`](../../docs/core_catalog/bindings/os.lm2#L6594):**

  ```lm2
  os\path\tinydir\tinydir_close(input_dir)
  ```

  **Implementation in header:** [tinydir.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-424)

  Source: [tinydir.h:242](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L242) · [random_access_sample.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L32)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_2585a83e8ccbd515).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Repository: tinydir: tinydir_close](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L242)

- [`os\path\tinydir_file_open`](../../docs/core_catalog/bindings/os.lm2#L6576)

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

  Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

  **Call shape [`tinydir_file_open`](../../docs/core_catalog/bindings/os.lm2#L6576):**

  ```lm2
  os\path\tinydir\tinydir_file_open(input_file input_path)
  ```

  **Implementation in header:** [tinydir.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-640)

  Source: [tinydir.h:254](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L254) · [file_open_sample.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/file_open_sample.c#L12)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_e12a950a0a52ddda).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Repository: tinydir: tinydir_file_open](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L254)

  <a id="scenario-more_systems_tinydir_file"></a>
  **Read the name and extension of an existing file**

  Create a small report.csv file and ask tinydir for its description. The lookup inspects a real file in the working directory.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsTinydirFile:
      return: int
      run:
          @Standard\File: output Standard\fopen("report.csv" "wb")
          Standard\assert(output != 0)
          Standard\assert(Standard\fputs("name,value\n" output) >= 0)
          Standard\assert(Standard\fclose(output) = 0)
          os\path\tinydir\tinydir_file: file
          Standard\assert(os\path\tinydir\tinydir_file_open(@file "report.csv") = 0)
          Standard\assert(file\is_reg != 0 && file\is_dir = 0)
          Standard\assert(Standard\strcmp(file\name "report.csv") = 0 && Standard\strcmp(file\extension "csv") = 0)
          Standard\assert(Standard\remove("report.csv") = 0)
          Standard\puts("file = report.csv; extension = csv")
          return: 0
  ```

  The description identifies a regular file and returns report.csv as its name and csv as its extension. Remove the temporary file after checking it.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinydir_file.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinydir_file.lm3&lang=en&ref=main#line-1)

- [`os\path\tinydir_next`](../../docs/core_catalog/bindings/os.lm2#L6586)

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

  Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

  **Call shape [`tinydir_next`](../../docs/core_catalog/bindings/os.lm2#L6586):**

  ```lm2
  os\path\tinydir\tinydir_next(input_dir)
  ```

  **Implementation in header:** [tinydir.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-457)

  Source: [tinydir.h:245](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L245) · [iterate_sample.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_9bd6fd5a2929cd21).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Repository: tinydir: tinydir_next](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L245)

- [`os\path\tinydir_open`](../../docs/core_catalog/bindings/os.lm2#L6546)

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

  Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

  **Call shape [`tinydir_open`](../../docs/core_catalog/bindings/os.lm2#L6546):**

  ```lm2
  os\path\tinydir\tinydir_open(input_dir input_path)
  ```

  **Implementation in header:** [tinydir.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-270)

  Source: [tinydir.h:235](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L235) · [tinydir.h:238](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_a1cfc64ca51a6dae).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Repository: tinydir: tinydir_open](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L238)

- [`os\path\tinydir_open_sorted`](../../docs/core_catalog/bindings/os.lm2#L6552)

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

  Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

  **Call shape [`tinydir_open_sorted`](../../docs/core_catalog/bindings/os.lm2#L6552):**

  ```lm2
  os\path\tinydir\tinydir_open_sorted(input_dir input_path)
  ```

  **Implementation in header:** [tinydir.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-361)

  Source: [tinydir.h:240](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L240) · [random_access_sample.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L8)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_01d45144eb37c616).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Repository: tinydir: tinydir_open_sorted](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L240)

- [`os\path\tinydir_open_subdir_n`](../../docs/core_catalog/bindings/os.lm2#L6564)

  **Call shape [`tinydir_open_subdir_n`](../../docs/core_catalog/bindings/os.lm2#L6564):**

  ```lm2
  os\path\tinydir\tinydir_open_subdir_n(input_dir input_i)
  ```

  **Implementation in header:** [tinydir.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-614)

  Source: [tinydir.h:251](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L251)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_816347a61128c803).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Repository: tinydir: tinydir_open_subdir_n](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L251)

- [`os\path\tinydir_readfile`](../../docs/core_catalog/bindings/os.lm2#L6519)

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

  Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

  **Call shape [`tinydir_readfile`](../../docs/core_catalog/bindings/os.lm2#L6519):**

  ```lm2
  os\path\tinydir\tinydir_readfile(input_dir input_file)
  ```

  **Implementation in header:** [tinydir.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-504)

  Source: [tinydir.h:247](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L247) · [iterate_sample.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_9bd92f3e865d3c91).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Repository: tinydir: tinydir_readfile](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L247)

- [`os\path\tinydir_readfile_n`](../../docs/core_catalog/bindings/os.lm2#L6533)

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

  Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

  **Call shape [`tinydir_readfile_n`](../../docs/core_catalog/bindings/os.lm2#L6533):**

  ```lm2
  os\path\tinydir\tinydir_readfile_n(input_dir input_file input_i)
  ```

  **Implementation in header:** [tinydir.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-594)

  Source: [tinydir.h:249](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L249) · [random_access_sample.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L17)

  [Full method reference](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_07a7326bf829b13b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Repository: tinydir: tinydir_readfile_n](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L249)

- [`os\path\wai_getExecutablePath`](../../docs/core_catalog/bindings/os.lm2#L6644)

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

  Example license — MIT.

  **Call shape [`wai_getExecutablePath`](../../docs/core_catalog/bindings/os.lm2#L6644):**

  ```lm2
  os\path\whereami\wai_getExecutablePath(input_out input_capacity input_dirname_length)
  ```

  <details>
  <summary>C implementation — source variants (6)</summary>

  - [whereami.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-152)
  - [whereami.c:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-203)
  - [whereami.c:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-391)
  - [whereami.c:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-499)
  - [whereami.c:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-607)
  - [whereami.c:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-712)

  </details>

  Source: [whereami.h:41](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L41) · [library.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L16)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_whereami.md#method-capi_5f8b741ff264264e).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Executable](https://en.wikipedia.org/wiki/Executable) · [Repository: whereami: wai_getExecutablePath](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L41)

  <a id="scenario-more_systems_executable_directory"></a>
  **Locate the running program’s directory**

  Query the executable path length, then allocate a buffer with one extra byte for the terminating zero.

  ```lm3
  include: "../bindings/os.lm2"
  include: "../bindings/standard.lm2"

  MoreSystemsExecutableDirectory:
      return: int
      run:
          int: length os\path\whereami\wai_getExecutablePath(0 0 0)
          int: directoryEnd 0
          Standard\assert(length > 0)
          @char: path Standard\malloc(length + 1)
          Standard\assert(path != 0)
          Standard\assert(os\path\whereami\wai_getExecutablePath(path length @directoryEnd) = length)
          path[length] := 0
          Standard\assert(path[0] = 47 && directoryEnd > 0 && directoryEnd < length)
          Standard\assert(path[directoryEnd] = 47)
          @Standard\File: file Standard\fopen(path "rb")
          Standard\assert(file != 0)
          Standard\assert(Standard\fclose(file) = 0)
          Standard\free(path)
          Standard\puts("executable path and directory boundary found")
          return: 0
  ```

  The second query returns an absolute path and the directory boundary. Check the separator and the file’s existence without assuming a temporary directory name.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_executable_directory.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_executable_directory.lm3&lang=en&ref=main#line-1)

- [`os\path\wai_getModulePath`](../../docs/core_catalog/bindings/os.lm2#L6651)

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

  Example license — MIT.

  **Call shape [`wai_getModulePath`](../../docs/core_catalog/bindings/os.lm2#L6651):**

  ```lm2
  os\path\whereami\wai_getModulePath(input_out input_capacity input_dirname_length)
  ```

  <details>
  <summary>C implementation — source variants (5)</summary>

  - [whereami.c:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-158)
  - [whereami.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-265)
  - [whereami.c:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-442)
  - [whereami.c:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-548)
  - [whereami.c:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-764)

  </details>

  Source: [whereami.h:63](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L63) · [library.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L30)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_whereami.md#method-capi_41dbd56714810e95).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Executable](https://en.wikipedia.org/wiki/Executable) · [Repository: whereami: wai_getModulePath](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L63)

<a id="example-capi_5f8b741ff264264e"></a>
### LMX example · `wai_getExecutablePath`

Measure the running program’s path by supplying zero capacity and null pointers for the path and directory length.

```lm2
PathBufferSize:
    @char: destination
    @int: directoryLength
    return: int
    run:
        int: capacity 0
        int: length os\path\whereami\wai_getExecutablePath(destination capacity directoryLength)
        if: length < 0
            return: length
        return: length + 1
```

Add one byte to the positive length for a terminator the caller can write. Preserve the negative error code on failure.

[`wai_getExecutablePath`](../../docs/core_catalog/bindings/help/extras_whereami.md#method-capi_5f8b741ff264264e) · [Reference inputs](../../docs/core_catalog/bindings/extras_whereami.help.lm2#L57) · [Call check](../../docs/core_catalog/bindings/extras_whereami.help.lm2#L74)

**Practical examples**

- [Locate the running program’s directory](../../docs/core_catalog/bindings/help/extras_whereami.md#scenario-more_systems_executable_directory)

<a id="example-capi_a1cfc64ca51a6dae"></a>
### LMX example · `tinydir_open`

Pass an empty C string as the path to TinyDir and supply storage for a directory object.

```lm2
EmptyDirectoryName:
    @os\path\tinydir\tinydir_dir: directory
    const_char_ptr: path
    return: int
    run:
        return: os\path\tinydir\tinydir_open(directory path)
```

Result −1 signals failure. The directory object is not ready for reading files.

[`tinydir_open`](../../docs/core_catalog/bindings/help/systems_tinydir.md#method-capi_a1cfc64ca51a6dae) · [Reference inputs](../../docs/core_catalog/bindings/systems_tinydir.help.lm2#L52) · [Call check](../../docs/core_catalog/bindings/systems_tinydir.help.lm2#L66)

**Practical examples**

- [Read the name and extension of an existing file](../../docs/core_catalog/bindings/help/systems_tinydir.md#scenario-more_systems_tinydir_file)
