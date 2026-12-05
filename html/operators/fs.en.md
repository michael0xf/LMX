# Files and directories

Files and directories — the Apache APR, FatFs, gb, littlefs, SDL 3 and SPIFFS libraries.

[All operator groups](../operators.en.md)

Group: `fs`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | [Catalog](../../docs/core_catalog/catalog/bundles_extra_gb.lmx) |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_apr.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |
| FatFs | [Help](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx) |
| littlefs | [Help](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx) |
| SPIFFS | [Help](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3) | [Catalog](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx) |

## Contents

- [Volumes, file systems and maintenance](#purpose-volumes)
- [Paths and file names](#purpose-paths)
- [Directories and traversal](#purpose-directories)
- [Opening and closing](#purpose-handles)
- [Reading and seeking](#purpose-reading)
- [Writing and modifying files](#purpose-writing)
- [File attributes, permissions and metadata](#purpose-metadata)
- [Buffers, memory and conversions](#purpose-support)

<a id="purpose-volumes"></a>
## Volumes, file systems and maintenance

- [`fs\SDL_GetStorageSpaceRemaining`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5326) — Queries the remaining space in a storage container.
- [`fs\SPIFFS_check`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L53) — Runs a consistency check on given filesystem.
- [`fs\SPIFFS_format`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L61) — Formats the entire file system.
- [`fs\SPIFFS_gc`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L66) — Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks.
- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L67) — Tries to find a block where most or all pages are deleted, and erase that block if found.
- [`fs\SPIFFS_mount`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L74) — Initializes the file system dynamic parameters and mounts the filesystem.
- [`fs\SPIFFS_mounted`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L75)
- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L80)
- [`fs\SPIFFS_unmount`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L88) — Unmounts the file system.
- [`fs\SPIFFS_vis`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L90) — Prints out a visualization of the filesystem.
- [`fs\disk_initialize`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L46)
- [`fs\disk_ioctl`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L47)
- [`fs\disk_read`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L48)
- [`fs\disk_status`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L49)
- [`fs\disk_write`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L50)
- [`fs\f_getfree`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L64)
- [`fs\f_getlabel`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L65)
- [`fs\f_mkfs`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L69)
- [`fs\f_mount`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L70)
- [`fs\f_setlabel`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L83)
- [`fs\lfs_format`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L78)
- [`fs\lfs_fs_gc`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L82)
- [`fs\lfs_fs_grow`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L83)
- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L84)
- [`fs\lfs_fs_traverse`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L87)
- [`fs\lfs_migrate`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L91)
- [`fs\lfs_mount`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L94)
- [`fs\lfs_unmount`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L105)

<a id="purpose-paths"></a>
## Paths and file names

- [`fs\SDL_GetBasePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5053) — Get the directory where the application was run from.
- [`fs\SDL_GetPathInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5248) — Get information about a filesystem path.
- [`fs\SDL_GetPrefPath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5260) — Get the user-and-app-specific path where files can be written.
- [`fs\SDL_GetStoragePathInfo`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5325) — Get information about a filesystem path in a storage container.
- [`fs\SDL_RemovePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5758) — Remove a file or an empty directory.
- [`fs\SDL_RemoveStoragePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5759) — Remove a file or an empty directory in a writable storage container.
- [`fs\SDL_RenamePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5763) — Rename a file or directory.
- [`fs\SDL_RenameStoragePath`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5764) — Rename a file or directory in a writable storage container.
- [`fs\apr_filepath_encoding`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L395) — Determine the encoding used internally by the FilePath functions
- [`fs\apr_filepath_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L396)
- [`fs\apr_filepath_list_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L397) — Merge a list of search path components into a single search path
- [`fs\apr_filepath_list_split`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L398) — Split a search path into separate components
- [`fs\apr_filepath_merge`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L399) — Merge additional file path onto the previously processed rootpath
- [`fs\apr_filepath_root`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L401) — Extract the rootpath from the given filepath
- [`fs\apr_filepath_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L402) — Set the default file path (for relative file names)

<a id="purpose-directories"></a>
## Directories and traversal

- [`fs\SDL_CreateDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4788) — Create a directory, and any missing parent directories.
- [`fs\SDL_CreateStorageDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4813) — Create a directory in a writable storage container.
- [`fs\SDL_EnumerateDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4910) — Enumerate a directory through a callback function.
- [`fs\SDL_EnumerateStorageDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4914) — Enumerate a directory in a storage container through a callback function.
- [`fs\SDL_GetCurrentDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5075) — Get what the system believes is the "current working directory."
- [`fs\SDL_GlobDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5405) — Enumerate a directory tree, filtered by pattern, and return a list.
- [`fs\SDL_GlobStorageDirectory`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5406) — Enumerate a directory tree, filtered by pattern, and return a list.
- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L77) — Opens a file by given dir entry.
- [`fs\apr_dir_close`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L314) — close the specified directory.
- [`fs\apr_dir_make`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L315) — Create a new directory on the file system.
- [`fs\apr_dir_make_recursive`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L316) — Creates a new directory on the file system, but behaves like 'mkdir -p'.
- [`fs\apr_dir_open`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L317) — Open the specified directory.
- [`fs\apr_dir_read`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L318) — Read the next entry from the specified directory.
- [`fs\apr_dir_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L319) — Remove directory from the file system.
- [`fs\apr_dir_rewind`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L320) — Rewind the directory to the first entry.
- [`fs\apr_temp_dir_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L790) — Find an existing directory suitable as a temporary storage location.
- [`fs\f_chdir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L51)
- [`fs\f_chdrive`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L52)
- [`fs\f_findfirst`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L60)
- [`fs\f_findnext`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L61)
- [`fs\f_mkdir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L68)
- [`fs\lfs_dir_close`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L61)
- [`fs\lfs_dir_open`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L62)
- [`fs\lfs_dir_read`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L63)
- [`fs\lfs_dir_rewind`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L64)
- [`fs\lfs_dir_seek`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L65)
- [`fs\lfs_dir_tell`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L66)
- [`fs\lfs_mkdir`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L93)

<a id="purpose-handles"></a>
## Opening and closing

- [`fs\SDL_CloseStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4756) — Closes and frees a storage container.
- [`fs\SDL_GetUserFolder`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5370) — Finds the most suitable user folder for a specific purpose.
- [`fs\SDL_OpenFileStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5648) — Opens up a container for local filesystem storage.
- [`fs\SDL_OpenStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5656) — Opens up a container using a client-provided storage interface.
- [`fs\SDL_OpenTitleStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5657) — Opens up a read-only container for the application's filesystem.
- [`fs\SDL_OpenUserStorage`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5659) — Opens up a container for a user's unique read/write filesystem.
- [`fs\SPIFFS_close`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L55)
- [`fs\SPIFFS_closedir`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L56) — Closes a directory stream
- [`fs\SPIFFS_creat`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L57) — Creates a new file.
- [`fs\SPIFFS_open`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L76) — Opens/creates a file.
- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L78) — Opens a file by given page index.
- [`fs\SPIFFS_opendir`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L79) — Opens a directory stream corresponding to the given name.
- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L85) — Registers a callback function that keeps track on operations on file headers.
- [`fs\apr_file_append`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L342) — Append the specified file to another file.
- [`fs\apr_file_attrs_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L343) — Set attributes of the specified file.
- [`fs\apr_file_buffer_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L344) — Give the specified apr file handle a new buffer
- [`fs\apr_file_close`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L346) — Close the specified file.
- [`fs\apr_file_data_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L348)
- [`fs\apr_file_data_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L349) — Set the data associated with the current file.
- [`fs\apr_file_dup`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L351) — Duplicate the specified file descriptor.
- [`fs\apr_file_dup2`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L352) — Duplicate the specified file descriptor and close the original
- [`fs\apr_file_flags_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L354) — Retrieve the flags that were passed into apr_file_open() when the file was opened.
- [`fs\apr_file_mktemp`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L361) — Open a temporary file
- [`fs\apr_file_name_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L363)
- [`fs\apr_file_namedpipe_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L364) — Create a named pipe.
- [`fs\apr_file_open`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L365) — Open the specified file.
- [`fs\apr_file_open_flags_stderr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L366) — open standard error as an apr file pointer, with flags.
- [`fs\apr_file_open_flags_stdin`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L367) — open standard input as an apr file pointer, with flags.
- [`fs\apr_file_open_flags_stdout`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L368) — open standard output as an apr file pointer, with flags.
- [`fs\apr_file_open_stderr`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L369) — Open standard error as an apr file pointer.
- [`fs\apr_file_open_stdin`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L370) — open standard input as an apr file pointer.
- [`fs\apr_file_open_stdout`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L371) — open standard output as an apr file pointer.
- [`fs\apr_file_perms_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L372) — set the specified file's permission bits.
- [`fs\apr_file_pipe_create`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L373)
- [`fs\apr_file_pipe_create_ex`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L374) — Create an anonymous pipe which portably supports async timeout options.
- [`fs\apr_file_pipe_create_pools`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L375) — Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool.
- [`fs\apr_file_setaside`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L386) — Move the specified file descriptor to a new pool
- [`fs\apr_file_trunc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L388) — Truncate the file's length to the specified offset
- [`fs\f_close`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L54)
- [`fs\f_closedir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L55)
- [`fs\f_fdisk`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L59)
- [`fs\f_open`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L71)
- [`fs\f_opendir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L72)
- [`fs\f_setcp`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L82)
- [`fs\gb_file_close`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L461)
- [`fs\gb_file_create`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L463)
- [`fs\gb_file_free_contents`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L465)
- [`fs\gb_file_get_standard`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L466)
- [`fs\gb_file_has_changed`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L467)
- [`fs\gb_file_move`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L469)
- [`fs\gb_file_name`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L470)
- [`fs\gb_file_new`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L471)
- [`fs\gb_file_open`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L472)
- [`fs\gb_file_open_mode`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L473)
- [`fs\gb_file_skip`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L482)
- [`fs\lfs_file_close`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L67)
- [`fs\lfs_file_open`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L68)
- [`fs\lfs_file_opencfg`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L69)

<a id="purpose-reading"></a>
## Reading and seeking

- [`fs\SDL_ReadStorageFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5726)
- [`fs\SDL_StorageReady`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6044) — Checks if the storage container is ready to use.
- [`fs\SPIFFS_eof`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L58) — Check if EOF reached.
- [`fs\SPIFFS_lseek`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L73) — Moves the read/write file offset.
- [`fs\SPIFFS_read`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L81) — Reads from given filehandle.
- [`fs\SPIFFS_readdir`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L82) — Reads a directory into given spifs_dirent struct.
- [`fs\SPIFFS_tell`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L87) — Get position in file.
- [`fs\apr_file_eof`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L353) — Are we at the end of the file
- [`fs\apr_file_getc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L356) — Read a character from the specified file.
- [`fs\apr_file_gets`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L357) — Read a line from the specified file
- [`fs\apr_file_read`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L381) — Read data from the specified file.
- [`fs\apr_file_read_full`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L382) — Read data from the specified file, ensuring that the buffer is filled before returning.
- [`fs\apr_file_seek`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L385) — Move the read/write file offset to a specified byte within a file.
- [`fs\apr_file_ungetc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L389) — Put a character back onto a specified stream.
- [`fs\f_getcwd`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L63)
- [`fs\f_gets`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L66)
- [`fs\f_lseek`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L67)
- [`fs\f_read`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L76)
- [`fs\f_readdir`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L77)
- [`fs\gb_file_read`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L474)
- [`fs\gb_file_read_at`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L475)
- [`fs\gb_file_read_at_check`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L476)
- [`fs\gb_file_read_contents`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L477)
- [`fs\gb_file_seek`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L479)
- [`fs\gb_file_seek_to_end`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L480)
- [`fs\gb_file_tell`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L483)
- [`fs\lfs_file_read`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L70)
- [`fs\lfs_file_rewind`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L71)
- [`fs\lfs_file_seek`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L72)
- [`fs\lfs_file_tell`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L75)

<a id="example-capi_59fbb6e1ff4223b9"></a>
### Example: `fs\f_read`

Read a three-byte file LMX using a four-byte destination, checking FR_OK and the three-byte output count.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_fatfs\capi_59fbb6e1ff4223b9(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_fp` | A valid open FIL at offset zero for a fixture-owned read-only file containing exactly the bytes LMX. |
| `arg_buff` | An admitted writable four-byte destination buffer. |
| `arg_btr` | `4` — Requested maximum byte count. |
| `arg_br` | A writable native UINT output slot for the byte count. |

Conditions of this example:

- Use a RAM-backed or isolated test volume with the retained ffconf.h and matching diskio implementation; no real filesystem is reformatted.
- Check mount and file-open results before admitting this request.
- The fixture owns the mounted volume and FIL. Keep the file open through the call, then close and unmount via FatFs.

The example check expects: `0`.

[Example and result check](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx)

<a id="example-capi_5066c634cb8c45e1"></a>
### Example: `fs\SPIFFS_read`

Read a fixture file containing the three bytes LMX and obtain a native byte count of 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_spiffs\capi_5066c634cb8c45e1(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_fs` | A successfully mounted fixture-owned SPIFFS instance backed by test RAM. |
| `arg_fh` | A valid readable descriptor positioned at the start of a file whose exact content is LMX. |
| `arg_buf` | An admitted writable three-byte buffer. |
| `arg_len` | `3` — Maximum read length. |

Conditions of this example:

- Use the pinned spiffs_config.h, matching typedef widths, and read/write/erase callbacks over a test memory region.
- The fixture verifies mount, file creation and reopen results before admitting the read; callbacks complete synchronously.
- The fixture owns the filesystem state, working buffers and descriptor. Close the descriptor before unmounting; no real flash device is altered.

The example check expects: `3`.

[Example and result check](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx)

<a id="purpose-writing"></a>
## Writing and modifying files

- [`fs\SDL_CopyFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4776)
- [`fs\SDL_CopyStorageFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4780) — Copy a file in a writable storage container.
- [`fs\SDL_WriteStorageFile`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6177) — Synchronously write a file from client memory into a storage container.
- [`fs\SPIFFS_fflush`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L60) — Flushes all pending write operations from cache for given file
- [`fs\SPIFFS_fremove`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L62) — Removes a file by filehandle
- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L64) — Truncates a file at given size
- [`fs\SPIFFS_remove`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L83) — Removes a file by path
- [`fs\SPIFFS_rename`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L84)
- [`fs\SPIFFS_write`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L91) — Writes to given filehandle.
- [`fs\apr_file_copy`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L347) — Copy the specified file to another file.
- [`fs\apr_file_datasync`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L350) — Transfer all file modified data to disk.
- [`fs\apr_file_flush`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L355) — Flush the file's buffer.
- [`fs\apr_file_link`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L359) — Create a hard link to the specified file.
- [`fs\apr_file_printf`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L378) — Write a string to a file using a printf format.
- [`fs\apr_file_putc`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L379) — Write a character into the specified file.
- [`fs\apr_file_puts`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L380) — Write the string into the specified file.
- [`fs\apr_file_remove`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L383) — Delete the specified file.
- [`fs\apr_file_rename`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L384) — Rename the specified file.
- [`fs\apr_file_sync`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L387) — Transfer all file modified data and metadata to disk.
- [`fs\apr_file_write`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L391) — Write data to the specified file.
- [`fs\apr_file_write_full`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L392) — Write data to the specified file, ensuring that all of the data is written before returning.
- [`fs\apr_file_writev`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L393) — Write data from iovec array to the specified file.
- [`fs\apr_file_writev_full`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L394) — Write data from iovec array to the specified file, ensuring that all of the data is written before returning.
- [`fs\f_expand`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L58)
- [`fs\f_forward`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L62)
- [`fs\f_printf`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L73)
- [`fs\f_putc`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L74)
- [`fs\f_puts`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L75)
- [`fs\f_rename`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L78)
- [`fs\f_sync`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L86)
- [`fs\f_truncate`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L88)
- [`fs\f_unlink`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L89)
- [`fs\f_write`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L92)
- [`fs\gb_file_copy`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L462)
- [`fs\gb_file_remove`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L478)
- [`fs\gb_file_truncate`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L484)
- [`fs\gb_file_write`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L485)
- [`fs\gb_file_write_at`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L486)
- [`fs\gb_file_write_at_check`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L487)
- [`fs\lfs_file_sync`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L74)
- [`fs\lfs_file_truncate`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L76)
- [`fs\lfs_file_write`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L77)
- [`fs\lfs_remove`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L97)
- [`fs\lfs_removeattr`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L98)
- [`fs\lfs_rename`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L99)

<a id="purpose-metadata"></a>
## File attributes, permissions and metadata

- [`fs\SDL_GetStorageFileSize`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5324) — Query the size of a file within a storage container.
- [`fs\SPIFFS_fstat`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L63) — Gets file status by filehandle
- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L65) — Updates file's metadata
- [`fs\SPIFFS_info`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L68)
- [`fs\SPIFFS_stat`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L86) — Gets file status by path
- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L89) — Updates file's metadata
- [`fs\apr_file_buffer_size_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L345) — Get the size of any buffer for the specified apr file handle
- [`fs\apr_file_info_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L358) — get the specified file's stats.
- [`fs\apr_file_lock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L360) — Establish a lock on the specified, open file.
- [`fs\apr_file_mtime_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L362) — Set the mtime of the specified file.
- [`fs\apr_file_pipe_timeout_get`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L376) — Get the timeout value for a pipe or manipulate the blocking state.
- [`fs\apr_file_pipe_timeout_set`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L377) — Set the timeout value for a pipe or manipulate the blocking state.
- [`fs\apr_file_unlock`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L390) — Remove any outstanding locks on the file.
- [`fs\apr_stat`](../../docs/core_catalog/catalog/platform_extra_apr.lmx#L761) — get the specified file's stats.
- [`fs\f_chmod`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L53)
- [`fs\f_stat`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L85)
- [`fs\f_utime`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L91)
- [`fs\gb_file_exists`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L464)
- [`fs\gb_file_last_write_time`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L468)
- [`fs\gb_file_size`](../../docs/core_catalog/catalog/bundles_extra_gb.lmx#L481)
- [`fs\get_fattime`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L102)
- [`fs\lfs_file_size`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L73)
- [`fs\lfs_fs_size`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L85)
- [`fs\lfs_fs_stat`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L86)
- [`fs\lfs_getattr`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L88)
- [`fs\lfs_setattr`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L101)
- [`fs\lfs_stat`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L102)

<a id="purpose-support"></a>
## Buffers, memory and conversions

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L50)
- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L51)
- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L52) — Utility function to get number of spiffs_page_ix entries a map buffer must contain on order to map given amount of file data in bytes.
- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L54)
- [`fs\SPIFFS_errno`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L59)
- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L69) — Maps the first level index lookup to a given memory map.
- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L70) — Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs_page_ix entries.
- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L71) — Moves the offset for the index map given in function SPIFFS_ix_map.
- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/catalog/storage_extra_spiffs.lmx#L72) — Unmaps the index lookup from this filehandle.
- [`fs\ff_memalloc`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L93)
- [`fs\ff_memfree`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L94)
- [`fs\ff_mutex_create`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L95)
- [`fs\ff_mutex_delete`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L96)
- [`fs\ff_mutex_give`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L97)
- [`fs\ff_mutex_take`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L98)
- [`fs\ff_oem2uni`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L99)
- [`fs\ff_uni2oem`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L100)
- [`fs\ff_wtoupper`](../../docs/core_catalog/catalog/storage_extra_fatfs.lmx#L101)
- [`fs\lfs_aligndown`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L57)
- [`fs\lfs_alignup`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L58)
- [`fs\lfs_crc`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L59)
- [`fs\lfs_ctz`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L60)
- [`fs\lfs_free`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L79)
- [`fs\lfs_frombe32`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L80)
- [`fs\lfs_fromle32`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L81)
- [`fs\lfs_malloc`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L89)
- [`fs\lfs_max`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L90)
- [`fs\lfs_min`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L92)
- [`fs\lfs_npw2`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L95)
- [`fs\lfs_popc`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L96)
- [`fs\lfs_scmp`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L100)
- [`fs\lfs_tobe32`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L103)
- [`fs\lfs_tole32`](../../docs/core_catalog/catalog/storage_extra_littlefs.lmx#L104)

<a id="example-capi_f288d7d026fe4d39"></a>
### Example: `fs\lfs_crc`

Update a CRC initialized to 0xffffffff with ASCII 123456789; retain the uncomplemented accumulator.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_storage_extra_littlefs\capi_f288d7d026fe4d39(request := activeRequest)
```

The prepared request contains these native arguments:

| Argument | Value and meaning |
| --- | --- |
| `arg_crc` | `4294967295` — Initial unsigned 32-bit CRC state. |
| `arg_buffer` | A readable contiguous buffer containing the nine ASCII digits 123456789. |
| `arg_size` | `9` — Number of input bytes. |

Conditions of this example:

- Use the retained default lfs_crc implementation, or an admitted LFS_CRC override that satisfies the same contract.
- The input buffer is read-only and is not retained. This calculation performs no filesystem I/O.

The example check expects: `873187033`.

[Example and result check](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx)

[All operator groups](../operators.en.md)
