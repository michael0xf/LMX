# systems:tinydir — method reference

Pinned source version: `1.2.6`. License: BSD-2-Clause.

<a id="example"></a>
## LMX example · `tinydir_open`

Pass an empty C string as the path to TinyDir and supply storage for a directory object.

```lm2
EmptyDirectoryName:
    @os\path\tinydir\tinydir_dir: directory
    const: @char: path
    return: int
    run:
        return: os\path\tinydir\tinydir_open(directory path)
```

Result −1 signals failure. The directory object is not ready for reading files.

[`tinydir_open`](#method-capi_a1cfc64ca51a6dae)

## Practical examples

- [Read the name and extension of an existing file](#scenario-more_systems_tinydir_file)

## Reading the reference

In a call shape, a name starting with `input_` stands for a value in the argument table. Prepare objects and buffers before calling and keep them alive while the library uses them.

[Argument types and their implementation code](../../types/README.en.md#type-registry).

† marks a meaning inferred from the argument name, type and purpose of the function. The source links follow each function.

<a id="method-capi_2585a83e8ccbd515"></a>
## `tinydir_close`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir` | `@tinydir_dir` | Open directory iterator holding its path, current entry and optional sorted entry array. † |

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

Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

**Call shape [`tinydir_close`](../os.lm2#L6766):**

```lm2
os\path\tinydir\tinydir_close(input_dir)
```

**Implementation in header:** [tinydir.h:424](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-424) · [LMX adapter: os.lm2:6762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6762)

Source: [tinydir.h:242](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-242) · [LMX adapter: os.lm2:6762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6762) · [random_access_sample.c:32](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=en#line-32)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [C source: tinydir.h:242 (tinydir: tinydir_close)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-242) · [LMX adapter: os.lm2:6762](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6762)


<a id="method-capi_e12a950a0a52ddda"></a>
## `tinydir_file_open`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `file` | `@tinydir_file` | Destination file record receiving its name, path, extension and file/directory attributes. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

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

Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

**Call shape [`tinydir_file_open`](../os.lm2#L6748):**

```lm2
os\path\tinydir\tinydir_file_open(input_file input_path)
```

**Implementation in header:** [tinydir.h:640](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-640) · [LMX adapter: os.lm2:6740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6740)

Source: [tinydir.h:254](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-254) · [LMX adapter: os.lm2:6740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6740) · [file_open_sample.c:12](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Ffile_open_sample.c&lang=en#line-12)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [C source: tinydir.h:254 (tinydir: tinydir_file_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-254) · [LMX adapter: os.lm2:6740](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6740)

<a id="scenario-more_systems_tinydir_file"></a>
**Read the name and extension of an existing file**

Create a small report.csv file and ask tinydir for its description. The lookup inspects a real file in the working directory.

```lm3
include: "../bindings/os.lm2"
include: "../bindings/standard.lm2"

MoreSystemsTinydirFile:
    return: int
    run:
        @Standard\File: output := Standard\fopen("report.csv" "wb")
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

[C99 prototype](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinydir_file.c&lang=en&ref=main#line-1) · [LMX source](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_systems_tinydir_file.lm3&lang=en&ref=main#line-1)


<a id="method-capi_9bd6fd5a2929cd21"></a>
## `tinydir_next`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir` | `@tinydir_dir` | Open directory iterator holding its path, current entry and optional sorted entry array. † |

**LMX result type:** `int`.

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

Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

**Call shape [`tinydir_next`](../os.lm2#L6758):**

```lm2
os\path\tinydir\tinydir_next(input_dir)
```

**Implementation in header:** [tinydir.h:457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-457) · [LMX adapter: os.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6753)

Source: [tinydir.h:245](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-245) · [LMX adapter: os.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6753) · [iterate_sample.c:29](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Fiterate_sample.c&lang=en#line-29)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [C source: tinydir.h:245 (tinydir: tinydir_next)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-245) · [LMX adapter: os.lm2:6753](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6753)


<a id="method-capi_a1cfc64ca51a6dae"></a>
## `tinydir_open`

declarations

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir` | `@tinydir_dir` | Destination directory iterator initialized with the opened path and entry state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_open ( tinydir_dir * dir , const char * path )
```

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

Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

**Call shape [`tinydir_open`](../os.lm2#L6717):**

```lm2
os\path\tinydir\tinydir_open(input_dir input_path)
```

**Implementation in header:** [tinydir.h:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-270) · [LMX adapter: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6709)

Source: [tinydir.h:235](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-235) · [LMX adapter: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6709) · [tinydir.h:238](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-238) · [LMX adapter: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6709) · [iterate_sample.c:7](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Fiterate_sample.c&lang=en#line-7)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [C source: tinydir.h:238 (tinydir: tinydir_open)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-238) · [LMX adapter: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6709)


<a id="method-capi_01d45144eb37c616"></a>
## `tinydir_open_sorted`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir` | `@tinydir_dir` | Destination directory iterator initialized with the opened path and entry state. † |
| `path` | `const: @char` | Filesystem path of the file or directory accessed by the operation. † |

**LMX result type:** `int`.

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

Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

**Call shape [`tinydir_open_sorted`](../os.lm2#L6723):**

```lm2
os\path\tinydir\tinydir_open_sorted(input_dir input_path)
```

**Implementation in header:** [tinydir.h:361](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-361) · [LMX adapter: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6709)

Source: [tinydir.h:240](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-240) · [LMX adapter: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6709) · [random_access_sample.c:8](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=en#line-8)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [C source: tinydir.h:240 (tinydir: tinydir_open_sorted)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-240) · [LMX adapter: os.lm2:6709](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6709)


<a id="method-capi_816347a61128c803"></a>
## `tinydir_open_subdir_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir` | `@tinydir_dir` | Open directory iterator holding its path, current entry and optional sorted entry array. † |
| `i` | `size_t` | Zero-based index in the directory's preloaded sorted entry array. † |

**LMX result type:** `int`.

```c
__attribute__ ( ( unused ) ) static int tinydir_open_subdir_n ( tinydir_dir * dir , size_t i )
```

**Native result:** `int`.

**Call shape [`tinydir_open_subdir_n`](../os.lm2#L6735):**

```lm2
os\path\tinydir\tinydir_open_subdir_n(input_dir input_i)
```

**Implementation in header:** [tinydir.h:614](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-614) · [LMX adapter: os.lm2:6728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6728)

Source: [tinydir.h:251](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-251) · [LMX adapter: os.lm2:6728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6728)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [C source: tinydir.h:251 (tinydir: tinydir_open_subdir_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-251) · [LMX adapter: os.lm2:6728](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6728)


<a id="method-capi_9bd92f3e865d3c91"></a>
## `tinydir_readfile`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir` | `const: @tinydir_dir` | Open directory iterator holding its path, current entry and optional sorted entry array. † |
| `file` | `@tinydir_file` | Destination file record receiving its name, path, extension and file/directory attributes. † |

**LMX result type:** `int`.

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

Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

**Call shape [`tinydir_readfile`](../os.lm2#L6688):**

```lm2
os\path\tinydir\tinydir_readfile(input_dir input_file)
```

**Implementation in header:** [tinydir.h:504](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-504) · [LMX adapter: os.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6679)

Source: [tinydir.h:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-247) · [LMX adapter: os.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6679) · [iterate_sample.c:16](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Fiterate_sample.c&lang=en#line-16)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [C source: tinydir.h:247 (tinydir: tinydir_readfile)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-247) · [LMX adapter: os.lm2:6679](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6679)


<a id="method-capi_07a7326bf829b13b"></a>
## `tinydir_readfile_n`

### Arguments

| Name | LMX type | Meaning |
|---|---|---|
| `dir` | `const: @tinydir_dir` | Open directory iterator holding its path, current entry and optional sorted entry array. † |
| `file` | `@tinydir_file` | Destination file record receiving its name, path, extension and file/directory attributes. † |
| `i` | `size_t` | Zero-based index in the directory's preloaded sorted entry array. † |

**LMX result type:** `int`.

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

Supply a readable local directory. The program reads file metadata. Example license — BSD-2-Clause.

**Call shape [`tinydir_readfile_n`](../os.lm2#L6704):**

```lm2
os\path\tinydir\tinydir_readfile_n(input_dir input_file input_i)
```

**Implementation in header:** [tinydir.h:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-594) · [LMX adapter: os.lm2:6693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6693)

Source: [tinydir.h:249](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-249) · [LMX adapter: os.lm2:6693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6693) · [random_access_sample.c:17](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fexamples%2Fupstream%2Ftinydir%2Fsamples%2Frandom_access_sample.c&lang=en#line-17)

**Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [C source: tinydir.h:249 (tinydir: tinydir_readfile_n)](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinydir%2Ftinydir.h&lang=en#line-249) · [LMX adapter: os.lm2:6693](../../../../html/read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fos.lm2&lang=en#line-6693)
