# extras:whereami — method reference

Pinned source version: `pinned upstream HEAD`. License: MIT.

<a id="example"></a>
## LMX example · `wai_getExecutablePath`

Measure the running program’s path by supplying zero capacity and null pointers for the path and directory length.

```lm2
PathBufferSize:
    @char: destination
    @int: directoryLength
    return: int
    run:
        int:
            capacity := 0
            length := os\path\whereami\wai_getExecutablePath(destination capacity directoryLength)
        if: length < 0
            return: length
        return: length + 1
```

Add one byte to the positive length for a terminator the caller can write. Preserve the negative error code on failure.

[`wai_getExecutablePath`](#method-capi_5f8b741ff264264e)

## Practical examples

- [Locate the running program’s directory](#scenario-more_systems_executable_directory)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_5f8b741ff264264e"></a>
## `wai_getExecutablePath`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@char` | Storage for the result produced by the operation. † |
| `capacity` | `int` | Capacity in bytes of the caller-provided path buffer. † |
| `dirname_length` | `@int` | Optional output receiving the directory-prefix length within the returned path. † |

**LMX result type:** `int`.

```c
int wai_getExecutablePath ( char * out , int capacity , int * dirname_length )
```

**Native result:** `int`.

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

**Call shape [`wai_getExecutablePath`](../os.lm2#L6821):**

```lm2
os\path\whereami\wai_getExecutablePath(input_out input_capacity input_dirname_length)
```

<details>
<summary>C implementation — source variants (6)</summary>

- [whereami.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-152)
- [whereami.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-203)
- [whereami.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-391)
- [whereami.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-499)
- [whereami.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-607)
- [whereami.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-712)

</details>

Source: [whereami.h:41](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=en#line-41) · [LMX adapter: os.lm2:6812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6812) · [library.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fwhereami%2Fexample%2Flibrary.c&lang=en#line-16)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Executable](https://en.wikipedia.org/wiki/Executable) · [C source: whereami.h:41 (whereami: wai_getExecutablePath)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=en#line-41) · [LMX adapter: os.lm2:6812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6812)

<a id="scenario-more_systems_executable_directory"></a>
**Locate the running program’s directory**

Query the executable path length, then allocate a buffer with one extra byte for the terminating zero.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"

MoreSystemsExecutableDirectory:
    return: int
    run:
        int:
            length := os\path\whereami\wai_getExecutablePath(0 0 0)
            directoryEnd := 0
        Standard\assert(length > 0)
        @char: path := Standard\malloc(length + 1)
        Standard\assert(path != 0)
        Standard\assert(os\path\whereami\wai_getExecutablePath(path length @directoryEnd) = length)
        path[length] := 0
        Standard\assert(path[0] = 47 && directoryEnd > 0 && directoryEnd < length)
        Standard\assert(path[directoryEnd] = 47)
        @Standard\File: file := Standard\fopen(path "rb")
        Standard\assert(file != 0)
        Standard\assert(Standard\fclose(file) = 0)
        Standard\free(path)
        Standard\puts("executable path and directory boundary found")
        return: 0
```

The second query returns an absolute path and the directory boundary. Check the separator and the file’s existence without assuming a temporary directory name.

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_executable_directory.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_executable_directory.lm3&lang=en&ref=main#line-1)


<a id="method-capi_41dbd56714810e95"></a>
## `wai_getModulePath`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `out` | `@char` | Storage for the result produced by the operation. † |
| `capacity` | `int` | Capacity in bytes of the caller-provided path buffer. † |
| `dirname_length` | `@int` | Optional output receiving the directory-prefix length within the returned path. † |

**LMX result type:** `int`.

```c
int wai_getModulePath ( char * out , int capacity , int * dirname_length )
```

**Native result:** `int`.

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

**Call shape [`wai_getModulePath`](../os.lm2#L6828):**

```lm2
os\path\whereami\wai_getModulePath(input_out input_capacity input_dirname_length)
```

<details>
<summary>C implementation — source variants (5)</summary>

- [whereami.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-158)
- [whereami.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-265)
- [whereami.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-442)
- [whereami.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-548)
- [whereami.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-764)

</details>

Source: [whereami.h:63](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=en#line-63) · [LMX adapter: os.lm2:6812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6812) · [library.c:30](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Fwhereami%2Fexample%2Flibrary.c&lang=en#line-30)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Executable](https://en.wikipedia.org/wiki/Executable) · [C source: whereami.h:63 (whereami: wai_getModulePath)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.h&lang=en#line-63) · [LMX adapter: os.lm2:6812](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6812)
