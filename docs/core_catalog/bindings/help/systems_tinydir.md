# systems:tinydir — method reference

Pinned source version: `1.2.6`. License: BSD-2-Clause.

Arguments are followed by source-derived usage, results and examples. Call shapes with prepared arguments are labelled separately from complete examples. Examples have not been executed.

<a id="method-capi_2585a83e8ccbd515"></a>
## `tinydir_close`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dir` | `tinydir_dir *` | Parameter of the source C declaration. |

```c
__attribute__ ( ( unused ) ) static void tinydir_close ( tinydir_dir * dir )
```

**Native result:** `void`.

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

**Call shape:**

```lm2
os\path\tinydir\tinydir_close(dir := input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinydir.h:242](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L242) · [random_access_sample.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L32)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_e12a950a0a52ddda"></a>
## `tinydir_file_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `file` | `tinydir_file *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |

```c
__attribute__ ( ( unused ) ) static int tinydir_file_open ( tinydir_file * file , const char * path )
```

**Native result:** `int`.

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

**Call shape:**

```lm2
os\path\tinydir\tinydir_file_open(file := input_file; path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinydir.h:254](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L254) · [file_open_sample.c:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/file_open_sample.c#L12)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9bd6fd5a2929cd21"></a>
## `tinydir_next`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dir` | `tinydir_dir *` | Parameter of the source C declaration. |

```c
__attribute__ ( ( unused ) ) static int tinydir_next ( tinydir_dir * dir )
```

**Native result:** `int`.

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

**Call shape:**

```lm2
os\path\tinydir\tinydir_next(dir := input_dir)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinydir.h:245](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L245) · [iterate_sample.c:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L29)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_a1cfc64ca51a6dae"></a>
## `tinydir_open`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dir` | `tinydir_dir *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |

```c
__attribute__ ( ( unused ) ) static int tinydir_open ( tinydir_dir * dir , const char * path )
```

declarations

**Native result:** `int`.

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

**Call shape:**

```lm2
os\path\tinydir\tinydir_open(dir := input_dir; path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinydir.h:235](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L235) · [tinydir.h:238](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L238) · [iterate_sample.c:7](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L7)


<a id="method-capi_01d45144eb37c616"></a>
## `tinydir_open_sorted`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dir` | `tinydir_dir *` | Parameter of the source C declaration. |
| `path` | `const char *` | Parameter of the source C declaration. |

```c
__attribute__ ( ( unused ) ) static int tinydir_open_sorted ( tinydir_dir * dir , const char * path )
```

**Native result:** `int`.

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

**Call shape:**

```lm2
os\path\tinydir\tinydir_open_sorted(dir := input_dir; path := input_path)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinydir.h:240](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L240) · [random_access_sample.c:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L8)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_816347a61128c803"></a>
## `tinydir_open_subdir_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dir` | `tinydir_dir *` | Parameter of the source C declaration. |
| `i` | `size_t` | Parameter of the source C declaration. |

```c
__attribute__ ( ( unused ) ) static int tinydir_open_subdir_n ( tinydir_dir * dir , size_t i )
```

**Native result:** `int`.

**Call shape:**

```lm2
os\path\tinydir\tinydir_open_subdir_n(dir := input_dir; i := input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinydir.h:251](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L251)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_9bd92f3e865d3c91"></a>
## `tinydir_readfile`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dir` | `const tinydir_dir *` | Parameter of the source C declaration. |
| `file` | `tinydir_file *` | Parameter of the source C declaration. |

```c
__attribute__ ( ( unused ) ) static int tinydir_readfile ( const tinydir_dir * dir , tinydir_file * file )
```

**Native result:** `int`.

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

**Call shape:**

```lm2
os\path\tinydir\tinydir_readfile(dir := input_dir; file := input_file)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinydir.h:247](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L247) · [iterate_sample.c:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/iterate_sample.c#L16)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.


<a id="method-capi_07a7326bf829b13b"></a>
## `tinydir_readfile_n`

### Arguments

| Name | Native type | Meaning |
|---|---|---|
| `dir` | `const tinydir_dir *` | Parameter of the source C declaration. |
| `file` | `tinydir_file *` | Parameter of the source C declaration. |
| `i` | `size_t` | Parameter of the source C declaration. |

```c
__attribute__ ( ( unused ) ) static int tinydir_readfile_n ( const tinydir_dir * dir , tinydir_file * file , size_t i )
```

**Native result:** `int`.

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

**Call shape:**

```lm2
os\path\tinydir\tinydir_readfile_n(dir := input_dir; file := input_file; i := input_i)
```

Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

Source: [tinydir.h:249](https://github.com/cxong/tinydir/blob/6ba79293a5e4ea015343e20453b4f4595c644515/tinydir.h#L249) · [random_access_sample.c:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/examples/upstream/tinydir/samples/random_access_sample.c#L17)

The retained source has no individual prose comment for this declaration. The signature and call shape above are source facts; operation-specific ownership and error conventions are not inferred from names.
