# extras:whereami — method reference

Pinned source version: `pinned upstream HEAD`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a reviewed interpretation from the argument name, type and function context; supporting sources appear with the function.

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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`wai_getExecutablePath`](../os.lm2#L6644):**

```lm2
os\path\whereami\wai_getExecutablePath(input_out input_capacity input_dirname_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [whereami.c:152](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-152) · [whereami.c:203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-203) · [whereami.c:391](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-391) · [whereami.c:499](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-499) · [whereami.c:607](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-607) · [whereami.c:712](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-712)

Source: [whereami.h:41](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L41) · [library.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L16)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Executable](https://en.wikipedia.org/wiki/Executable) · [Repository: whereami: wai_getExecutablePath](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L41)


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

Excerpt from the original upstream usage program; open the source for includes, initialization, cleanup and support files. License: MIT. Execution: NOT_RUN.

**Call shape [`wai_getModulePath`](../os.lm2#L6651):**

```lm2
os\path\whereami\wai_getModulePath(input_out input_capacity input_dirname_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

**C implementation — source variants:** [whereami.c:158](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-158) · [whereami.c:265](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-265) · [whereami.c:442](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-442) · [whereami.c:548](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-548) · [whereami.c:764](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fwhereami%2Fsrc%2Fwhereami.c&lang=en#line-764)

Source: [whereami.h:63](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L63) · [library.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L30)

**Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Executable](https://en.wikipedia.org/wiki/Executable) · [Repository: whereami: wai_getModulePath](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L63)
