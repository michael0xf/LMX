# extras:whereami — method reference

Pinned source version: `pinned upstream HEAD`. License: MIT.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_5f8b741ff264264e"></a>
## `wai_getExecutablePath`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out` | `char *` | Parameter of the source C declaration. |
| `capacity` | `int` | Parameter of the source C declaration. |
| `dirname_length` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
os\path\whereami\wai_getExecutablePath(out := input_out; capacity := input_capacity; dirname_length := input_dirname_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [whereami.h:41](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L41) · [library.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_41dbd56714810e95"></a>
## `wai_getModulePath`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `out` | `char *` | Parameter of the source C declaration. |
| `capacity` | `int` | Parameter of the source C declaration. |
| `dirname_length` | `int *` | Parameter of the source C declaration. |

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

**Call shape:**

```lm2
os\path\whereami\wai_getModulePath(out := input_out; capacity := input_capacity; dirname_length := input_dirname_length)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [whereami.h:63](https://github.com/gpakosz/whereami/blob/dcb52a058dc14530ba9ae05e4339bd3ddfae0e0e/src/whereami.h#L63) · [library.c:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/whereami/example/library.c#L30)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
