# Files and directories

Files and directories — the Apache APR, FatFs, gb, littlefs, SDL 3 and SPIFFS libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `fs`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/bundles_extra_gb.lm3) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_apr.lm3) | Portable files and directories, buffering, locking and metadata. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | Platform directories and file access through the storage interface. |
| FatFs | [Help](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3) | FAT filesystem implementation over an application-supplied block-device interface. |
| littlefs | [Help](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3) | A small power-loss-resilient filesystem whose metadata uses an incremental CRC helper. |
| SPIFFS | [Help](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3) | A small flash filesystem with application-owned flash callbacks and file descriptors. |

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

Mount a volume before file operations. Formatting creates a filesystem; checking and garbage collection maintain its state. Unmounting ends access.

| Arguments | Meaning and use |
| --- | --- |
| `fs`, `lfs`, `storage`, `fatfs` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `pdrv`, `config`, `buff`, `sector`, `count`, `work`, `cfg`, `block_count` | Device configuration and filesystem work buffers. Sector/count selects a physical-device range; cache and descriptor-table storage has separate capacities. |

- [`fs\SDL_GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49839) — Queries the remaining space in a storage container.
- [`fs\SPIFFS_check`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L426) — Runs a consistency check on given filesystem.
- [`fs\SPIFFS_format`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L527) — Formats the entire file system.
- [`fs\SPIFFS_gc`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L594) — Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks.
- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L607) — Tries to find a block where most or all pages are deleted, and erase that block if found.
- [`fs\SPIFFS_mount`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L706) — Initializes the file system dynamic parameters and mounts the filesystem.
- [`fs\SPIFFS_mounted`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L725)
- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L796)
- [`fs\SPIFFS_unmount`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L903) — Unmounts the file system.
- [`fs\SPIFFS_vis`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L929) — Prints out a visualization of the filesystem.
- [`fs\disk_initialize`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L450)
- [`fs\disk_ioctl`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L462)
- [`fs\disk_read`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L476)
- [`fs\disk_status`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L491)
- [`fs\disk_write`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L503)
- [`fs\f_getfree`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L664)
- [`fs\f_getlabel`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L678)
- [`fs\f_mkfs`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L731)
- [`fs\f_mount`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L746)
- [`fs\f_setlabel`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L880)
- [`fs\lfs_format`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L738)
- [`fs\lfs_fs_gc`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L787)
- [`fs\lfs_fs_grow`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L799)
- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L812)
- [`fs\lfs_fs_traverse`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L849)
- [`fs\lfs_migrate`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L904)
- [`fs\lfs_mount`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L943)
- [`fs\lfs_unmount`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1088)

<a id="purpose-paths"></a>
## Paths and file names

A path locates a file relative to a current directory, root or selected storage. System-path lookup and renaming use the corresponding platform API.

| Arguments | Meaning and use |
| --- | --- |
| `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `newpath`, `oldpath`, `filepath` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `p`, `flags`, `liststr`, `pathelts`, `rootpath`, `addpath`, `org`, `app` | Path components, root and appended part, or organization/application for a system directory. Flags/style controls normalization and path syntax. |

- [`fs\SDL_GetBasePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46675) — Get the directory where the application was run from.
- [`fs\SDL_GetPathInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L48883) — Get information about a filesystem path.
- [`fs\SDL_GetPrefPath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49020) — Get the user-and-app-specific path where files can be written.
- [`fs\SDL_GetStoragePathInfo`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49825) — Get information about a filesystem path in a storage container.
- [`fs\SDL_RemovePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53101) — Remove a file or an empty directory.
- [`fs\SDL_RemoveStoragePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53113) — Remove a file or an empty directory in a writable storage container.
- [`fs\SDL_RenamePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53162) — Rename a file or directory.
- [`fs\SDL_RenameStoragePath`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53175) — Rename a file or directory in a writable storage container.
- [`fs\apr_filepath_encoding`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7031) — Determine the encoding used internally by the FilePath functions
- [`fs\apr_filepath_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7044)
- [`fs\apr_filepath_list_merge`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7058) — Merge a list of search path components into a single search path
- [`fs\apr_filepath_list_split`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7072) — Split a search path into separate components
- [`fs\apr_filepath_merge`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7086) — Merge additional file path onto the previously processed rootpath
- [`fs\apr_filepath_root`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7114) — Extract the rootpath from the given filepath
- [`fs\apr_filepath_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7129) — Set the default file path (for relative file names)

<a id="purpose-directories"></a>
## Directories and traversal

Create a directory, open it for iteration or enumerate it through a callback. Read entry information before the next step when the chosen interface reuses its buffer.

| Arguments | Meaning and use |
| --- | --- |
| `lfs`, `dir`, `storage`, `dp`, `fs` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `dirname` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `pattern`, `callback`, `userdata`, `fno`, `count`, `perm`, `e`, `info` | An entry pattern, traversal callback and entry information. Wanted selects metadata fields; off is the directory position, and perm/mode sets new-directory permissions. |

- [`fs\SDL_CreateDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44600) — Create a directory, and any missing parent directories.
- [`fs\SDL_CreateStorageDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44916) — Create a directory in a writable storage container.
- [`fs\SDL_EnumerateDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45755) — Enumerate a directory through a callback function.
- [`fs\SDL_EnumerateStorageDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45783) — Enumerate a directory in a storage container through a callback function.
- [`fs\SDL_GetCurrentDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46885) — Get what the system believes is the "current working directory."
- [`fs\SDL_GlobDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50757) — Enumerate a directory tree, filtered by pattern, and return a list.
- [`fs\SDL_GlobStorageDirectory`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50772) — Enumerate a directory tree, filtered by pattern, and return a list.
- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L752) — Opens a file by given dir entry.
- [`fs\apr_dir_close`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5897) — close the specified directory.
- [`fs\apr_dir_make`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5909) — Create a new directory on the file system.
- [`fs\apr_dir_make_recursive`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5923) — Creates a new directory on the file system, but behaves like 'mkdir -p'.
- [`fs\apr_dir_open`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5937) — Open the specified directory.
- [`fs\apr_dir_read`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5951) — Read the next entry from the specified directory.
- [`fs\apr_dir_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5965) — Remove directory from the file system.
- [`fs\apr_dir_rewind`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L5978) — Rewind the directory to the first entry.
- [`fs\apr_temp_dir_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11706) — Find an existing directory suitable as a temporary storage location.
- [`fs\f_chdir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L518)
- [`fs\f_chdrive`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L530)
- [`fs\f_findfirst`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L608)
- [`fs\f_findnext`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L623)
- [`fs\f_mkdir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L719)
- [`fs\lfs_dir_close`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L502)
- [`fs\lfs_dir_open`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L515)
- [`fs\lfs_dir_read`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L529)
- [`fs\lfs_dir_rewind`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L543)
- [`fs\lfs_dir_seek`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L556)
- [`fs\lfs_dir_tell`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L570)
- [`fs\lfs_mkdir`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L930)

<a id="purpose-handles"></a>
## Opening and closing

Opening associates a path and access mode with a handle. Files, directories and storage objects have different types and close operations; finish dependent reads and writes before closing.

### Standard I/O streams and pipes

| Arguments | Meaning and use |
| --- | --- |
| `thefile` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `filename` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `pool`, `in`, `out`, `flags`, `blocking`, `std`, `pool_in`, `pool_out` | Pipe ends, blocking mode and the selected standard stream. Memory pools control APR handle lifetime. |

- [`fs\apr_file_namedpipe_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6603) — Create a named pipe.
- [`fs\apr_file_open_flags_stderr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6633) — open standard error as an apr file pointer, with flags.
- [`fs\apr_file_open_flags_stdin`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6647) — open standard input as an apr file pointer, with flags.
- [`fs\apr_file_open_flags_stdout`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6661) — open standard output as an apr file pointer, with flags.
- [`fs\apr_file_open_stderr`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6675) — Open standard error as an apr file pointer.
- [`fs\apr_file_open_stdin`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6688) — open standard input as an apr file pointer.
- [`fs\apr_file_open_stdout`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6701) — open standard output as an apr file pointer.
- [`fs\apr_file_pipe_create`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6727)
- [`fs\apr_file_pipe_create_ex`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6741) — Create an anonymous pipe which portably supports async timeout options.
- [`fs\apr_file_pipe_create_pools`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6756) — Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool.
- [`fs\gb_file_get_standard`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3730)

### Storage objects and system directories

| Arguments | Meaning and use |
| --- | --- |
| `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `props`, `iface`, `userdata`, `override`, `org`, `app`, `folder` | SDL storage settings, interface implementation and its userdata. Org/app selects application storage; folder selects a system directory. |

- [`fs\SDL_CloseStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44273) — Closes and frees a storage container.
- [`fs\SDL_GetUserFolder`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L50354) — Finds the most suitable user folder for a specific purpose.
- [`fs\SDL_OpenFileStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52092) — Opens up a container for local filesystem storage.
- [`fs\SDL_OpenStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52188) — Opens up a container using a client-provided storage interface.
- [`fs\SDL_OpenTitleStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52201) — Opens up a read-only container for the application's filesystem.
- [`fs\SDL_OpenUserStorage`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52226) — Opens up a container for a user's unique read/write filesystem.

### Opening, creating, closing and duplicating handles

| Arguments | Meaning and use |
| --- | --- |
| `file`, `fs`, `lfs`, `fp`, `dp`, `fh` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filename`, `fname`, `name` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `mode`, `flags`, `new_file`, `old_file`, `flag`, `perm`, `newf`, `templ` | Open mode/permissions, source/new handles for duplication, a temporary-name template and file-buffer configuration. |

- [`fs\SPIFFS_close`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L450)
- [`fs\SPIFFS_closedir`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L463) — Closes a directory stream
- [`fs\SPIFFS_creat`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L475) — Creates a new file.
- [`fs\SPIFFS_open`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L737) — Opens/creates a file.
- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L767) — Opens a file by given page index.
- [`fs\SPIFFS_opendir`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L782) — Opens a directory stream corresponding to the given name.
- [`fs\apr_file_close`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6362) — Close the specified file.
- [`fs\apr_file_dup`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6430) — Duplicate the specified file descriptor.
- [`fs\apr_file_dup2`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6444) — Duplicate the specified file descriptor and close the original
- [`fs\apr_file_mktemp`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6561) — Open a temporary file
- [`fs\apr_file_open`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6617) — Open the specified file.
- [`fs\f_close`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L556)
- [`fs\f_closedir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L568)
- [`fs\f_open`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L760)
- [`fs\f_opendir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L774)
- [`fs\gb_file_close`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3667)
- [`fs\gb_file_create`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3693)
- [`fs\gb_file_open`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3806)
- [`fs\gb_file_open_mode`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3819)
- [`fs\lfs_file_close`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L583)
- [`fs\lfs_file_open`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L596)
- [`fs\lfs_file_opencfg`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L611)

### Buffers, properties and supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `file`, `thefile`, `fs`, `fp`, `fd` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `fname`, `filename`, `from_path`, `to_path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `data`, `key`, `perms`, `buffer`, `bufsize`, `cleanup`, `attributes`, `attr_mask` | File buffering/user data, cleanup/event callback, permissions and an attribute-change mask. Offset/bytes specifies a position change. |

- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L863) — Registers a callback function that keeps track on operations on file headers.
- [`fs\apr_file_append`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6306) — Append the specified file to another file.
- [`fs\apr_file_attrs_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6321) — Set attributes of the specified file.
- [`fs\apr_file_buffer_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6336) — Give the specified apr file handle a new buffer
- [`fs\apr_file_data_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6389)
- [`fs\apr_file_data_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6403) — Set the data associated with the current file.
- [`fs\apr_file_flags_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6470) — Retrieve the flags that were passed into apr_file_open() when the file was opened.
- [`fs\apr_file_name_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6590)
- [`fs\apr_file_perms_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6714) — set the specified file's permission bits.
- [`fs\apr_file_setaside`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6908) — Move the specified file descriptor to a new pool
- [`fs\apr_file_trunc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6934) — Truncate the file's length to the specified offset
- [`fs\f_fdisk`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L594)
- [`fs\f_setcp`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L868)
- [`fs\gb_file_free_contents`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3718)
- [`fs\gb_file_has_changed`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3742)
- [`fs\gb_file_move`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3766)
- [`fs\gb_file_name`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3779)
- [`fs\gb_file_new`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3791)
- [`fs\gb_file_skip`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3941)

<a id="purpose-reading"></a>
## Reading and seeking

Track the actual number of bytes read, which can be less than requested. Seeking changes the current file position; end of file and errors are checked according to the selected API.

| Arguments | Meaning and use |
| --- | --- |
| `file`, `thefile`, `fs`, `lfs`, `fh`, `fp`, `storage`, `dp` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filepath` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `buffer`, `size`, `len`, `buf`, `buff`, `nbytes`, `bytes_read`, `destination` | Destination buffer and requested byte count. Bytes_read/br or the API’s counter receives the actual count, which can be smaller than requested. |
| `offset`, `whence`, `ch`, `offs`, `off`, `ofs`, `fptr`, `where` | Seek offset and origin, or storage for one character. Zero_terminate requests NUL termination in the corresponding string-reading variant. |

- [`fs\SDL_ReadStorageFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52688)
- [`fs\SDL_StorageReady`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56097) — Checks if the storage container is ready to use.
- [`fs\SPIFFS_eof`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L489) — Check if EOF reached.
- [`fs\SPIFFS_lseek`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L691) — Moves the read/write file offset.
- [`fs\SPIFFS_read`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L808) — Reads from given filehandle.
- [`fs\SPIFFS_readdir`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L823) — Reads a directory into given spifs_dirent struct.
- [`fs\SPIFFS_tell`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L890) — Get position in file.
- [`fs\apr_file_eof`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6458) — Are we at the end of the file
- [`fs\apr_file_getc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6494) — Read a character from the specified file.
- [`fs\apr_file_gets`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6507) — Read a line from the specified file
- [`fs\apr_file_read`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6838) — Read data from the specified file.
- [`fs\apr_file_read_full`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6852) — Read data from the specified file, ensuring that the buffer is filled before returning.
- [`fs\apr_file_seek`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6894) — Move the read/write file offset to a specified byte within a file.
- [`fs\apr_file_ungetc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6947) — Put a character back onto a specified stream.
- [`fs\f_getcwd`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L651)
- [`fs\f_gets`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L692)
- [`fs\f_lseek`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L706)
- [`fs\f_read`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L827)
- [`fs\f_readdir`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L842)
- [`fs\gb_file_read`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3833)
- [`fs\gb_file_read_at`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3847)
- [`fs\gb_file_read_at_check`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3862)
- [`fs\gb_file_read_contents`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3878)
- [`fs\gb_file_seek`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3904)
- [`fs\gb_file_seek_to_end`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3917)
- [`fs\gb_file_tell`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3954)
- [`fs\lfs_file_read`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L627)
- [`fs\lfs_file_rewind`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L642)
- [`fs\lfs_file_seek`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L655)
- [`fs\lfs_file_tell`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L696)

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

[LMX example](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx#L62) · [LMX test](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx#L89)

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

[LMX example](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx#L63) · [LMX test](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx#L95)

<a id="purpose-writing"></a>
## Writing and modifying files

Writing transfers bytes to a file and reports its result. Flush or sync persists buffered changes; truncation, renaming and removal are separate operations.

| Arguments | Meaning and use |
| --- | --- |
| `thefile`, `file`, `fp`, `fs`, `lfs`, `fh`, `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `oldpath`, `newpath`, `from_path`, `to_path`, `filename` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `size`, `buffer`, `nbytes`, `buf`, `bytes_written`, `vec`, `nvec`, `source` | Source bytes and count; bytes_written/bf receives the actual count written. Vec/nvec supplies a buffer array for writev. |
| `str`, `offset`, `varargs`, `fsz`, `new_size`, `format`, `ch` | Write position or a new file size; format/varargs and str/ch supplies formatted text, a string or a character. |

- [`fs\SDL_CopyFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44445)
- [`fs\SDL_CopyStorageFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44505) — Copy a file in a writable storage container.
- [`fs\SDL_WriteStorageFile`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L57104) — Synchronously write a file from client memory into a storage container.
- [`fs\SPIFFS_fflush`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L514) — Flushes all pending write operations from cache for given file
- [`fs\SPIFFS_fremove`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L539) — Removes a file by filehandle
- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L566) — Truncates a file at given size
- [`fs\SPIFFS_remove`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L836) — Removes a file by path
- [`fs\SPIFFS_rename`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L849)
- [`fs\SPIFFS_write`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L941) — Writes to given filehandle.
- [`fs\apr_file_copy`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6374) — Copy the specified file to another file.
- [`fs\apr_file_datasync`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6418) — Transfer all file modified data to disk.
- [`fs\apr_file_flush`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6482) — Flush the file's buffer.
- [`fs\apr_file_link`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6535) — Create a hard link to the specified file.
- [`fs\apr_file_printf`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6798) — Write a string to a file using a printf format.
- [`fs\apr_file_putc`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6812) — Write a character into the specified file.
- [`fs\apr_file_puts`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6825) — Write the string into the specified file.
- [`fs\apr_file_remove`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6867) — Delete the specified file.
- [`fs\apr_file_rename`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6880) — Rename the specified file.
- [`fs\apr_file_sync`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6922) — Transfer all file modified data and metadata to disk.
- [`fs\apr_file_write`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6972) — Write data to the specified file.
- [`fs\apr_file_write_full`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6986) — Write data to the specified file, ensuring that all of the data is written before returning.
- [`fs\apr_file_writev`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7001) — Write data from iovec array to the specified file.
- [`fs\apr_file_writev_full`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L7016) — Write data from iovec array to the specified file, ensuring that all of the data is written before returning.
- [`fs\f_expand`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L580)
- [`fs\f_forward`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L636)
- [`fs\f_printf`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L787)
- [`fs\f_putc`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L801)
- [`fs\f_puts`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L814)
- [`fs\f_rename`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L855)
- [`fs\f_sync`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L905)
- [`fs\f_truncate`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L917)
- [`fs\f_unlink`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L929)
- [`fs\f_write`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L954)
- [`fs\gb_file_copy`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3679)
- [`fs\gb_file_remove`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3892)
- [`fs\gb_file_truncate`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3966)
- [`fs\gb_file_write`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3979)
- [`fs\gb_file_write_at`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3993)
- [`fs\gb_file_write_at_check`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L4008)
- [`fs\lfs_file_sync`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L683)
- [`fs\lfs_file_truncate`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L709)
- [`fs\lfs_file_write`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L723)
- [`fs\lfs_remove`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L980)
- [`fs\lfs_removeattr`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L993)
- [`fs\lfs_rename`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1007)

<a id="purpose-metadata"></a>
## File attributes, permissions and metadata

Metadata describes file size, type, permissions and timestamps. Locks control shared access, while buffer information applies to an open handle.

| Arguments | Meaning and use |
| --- | --- |
| `lfs`, `fs`, `thefile`, `file`, `fh`, `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filepath`, `fname`, `name` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `finfo`, `fno`, `meta`, `wanted`, `timeout`, `buffer`, `size`, `info` | File metadata/attributes and requested-field mask; mtime sets modification time, and total/used receives storage capacity/usage. |

- [`fs\SDL_GetStorageFileSize`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L49811) — Query the size of a file within a storage container.
- [`fs\SPIFFS_fstat`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L552) — Gets file status by filehandle
- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L580) — Updates file's metadata
- [`fs\SPIFFS_info`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L620)
- [`fs\SPIFFS_stat`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L876) — Gets file status by path
- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L915) — Updates file's metadata
- [`fs\apr_file_buffer_size_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6350) — Get the size of any buffer for the specified apr file handle
- [`fs\apr_file_info_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6521) — get the specified file's stats.
- [`fs\apr_file_lock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6548) — Establish a lock on the specified, open file.
- [`fs\apr_file_mtime_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6576) — Set the mtime of the specified file.
- [`fs\apr_file_pipe_timeout_get`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6772) — Get the timeout value for a pipe or manipulate the blocking state.
- [`fs\apr_file_pipe_timeout_set`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6785) — Set the timeout value for a pipe or manipulate the blocking state.
- [`fs\apr_file_unlock`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L6960) — Remove any outstanding locks on the file.
- [`fs\apr_stat`](../../docs/core_catalog/bindings/platform_extra_apr.lm3#L11321) — get the specified file's stats.
- [`fs\f_chmod`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L542)
- [`fs\f_stat`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L892)
- [`fs\f_utime`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L941)
- [`fs\gb_file_exists`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3706)
- [`fs\gb_file_last_write_time`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3754)
- [`fs\gb_file_size`](../../docs/core_catalog/bindings/bundles_extra_gb.lm3#L3929)
- [`fs\get_fattime`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1079)
- [`fs\lfs_file_size`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L670)
- [`fs\lfs_fs_size`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L824)
- [`fs\lfs_fs_stat`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L836)
- [`fs\lfs_getattr`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L863)
- [`fs\lfs_setattr`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1034)
- [`fs\lfs_stat`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1050)

<a id="purpose-support"></a>
## Buffers, memory and conversions

Helpers size descriptor and cache memory, map indexes to bytes and inspect errors. Buffer capacity and processed byte count remain separate values.

| Arguments | Meaning and use |
| --- | --- |
| `fs`, `fh` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `a`, `b`, `cp`, `uni`, `alignment`, `size`, `oem`, `num_pages` | Support-memory size/alignment, page map and byte range, or a code-page character to convert. CRC takes bytes and prior checksum state. |

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L387)
- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L400)
- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L413) — Utility function to get number of spiffs_page_ix entries a map buffer must contain on order to map given amount of file data in bytes.
- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L438)
- [`fs\SPIFFS_errno`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L502)
- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L634) — Maps the first level index lookup to a given memory map.
- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L651) — Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs_page_ix entries.
- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L664) — Moves the offset for the index map given in function SPIFFS_ix_map.
- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/storage_extra_spiffs.lm3#L678) — Unmaps the index lookup from this filehandle.
- [`fs\ff_memalloc`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L969)
- [`fs\ff_memfree`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L981)
- [`fs\ff_mutex_create`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L993)
- [`fs\ff_mutex_delete`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1005)
- [`fs\ff_mutex_give`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1017)
- [`fs\ff_mutex_take`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1029)
- [`fs\ff_oem2uni`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1041)
- [`fs\ff_uni2oem`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1054)
- [`fs\ff_wtoupper`](../../docs/core_catalog/bindings/storage_extra_fatfs.lm3#L1067)
- [`fs\lfs_aligndown`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L450)
- [`fs\lfs_alignup`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L463)
- [`fs\lfs_crc`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L476)
- [`fs\lfs_ctz`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L490)
- [`fs\lfs_free`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L751)
- [`fs\lfs_frombe32`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L763)
- [`fs\lfs_fromle32`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L775)
- [`fs\lfs_malloc`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L879)
- [`fs\lfs_max`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L891)
- [`fs\lfs_min`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L917)
- [`fs\lfs_npw2`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L956)
- [`fs\lfs_popc`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L968)
- [`fs\lfs_scmp`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1021)
- [`fs\lfs_tobe32`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1064)
- [`fs\lfs_tole32`](../../docs/core_catalog/bindings/storage_extra_littlefs.lm3#L1076)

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

[LMX example](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx#L53) · [LMX test](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx#L70)

[All operator groups](../operators.en.md)
