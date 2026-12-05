# Files and directories

Files and directories — the Apache APR, FatFs, gb, littlefs, SDL 3 and SPIFFS libraries.

[All operator groups](../operators.en.md)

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

- `fs\SDL_GetStorageSpaceRemaining` — Queries the remaining space in a storage container.
- `fs\SPIFFS_check` — Runs a consistency check on given filesystem.
- `fs\SPIFFS_format` — Formats the entire file system.
- `fs\SPIFFS_gc` — Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks.
- `fs\SPIFFS_gc_quick` — Tries to find a block where most or all pages are deleted, and erase that block if found.
- `fs\SPIFFS_mount` — Initializes the file system dynamic parameters and mounts the filesystem.
- `fs\SPIFFS_mounted`
- `fs\SPIFFS_probe_fs`
- `fs\SPIFFS_unmount` — Unmounts the file system.
- `fs\SPIFFS_vis` — Prints out a visualization of the filesystem.
- `fs\disk_initialize`
- `fs\disk_ioctl`
- `fs\disk_read`
- `fs\disk_status`
- `fs\disk_write`
- `fs\f_getfree`
- `fs\f_getlabel`
- `fs\f_mkfs`
- `fs\f_mount`
- `fs\f_setlabel`
- `fs\lfs_format`
- `fs\lfs_fs_gc`
- `fs\lfs_fs_grow`
- `fs\lfs_fs_mkconsistent`
- `fs\lfs_fs_traverse`
- `fs\lfs_migrate`
- `fs\lfs_mount`
- `fs\lfs_unmount`

<a id="purpose-paths"></a>
## Paths and file names

A path locates a file relative to a current directory, root or selected storage. System-path lookup and renaming use the corresponding platform API.

- `fs\SDL_GetBasePath` — Get the directory where the application was run from.
- `fs\SDL_GetPathInfo` — Get information about a filesystem path.
- `fs\SDL_GetPrefPath` — Get the user-and-app-specific path where files can be written.
- `fs\SDL_GetStoragePathInfo` — Get information about a filesystem path in a storage container.
- `fs\SDL_RemovePath` — Remove a file or an empty directory.
- `fs\SDL_RemoveStoragePath` — Remove a file or an empty directory in a writable storage container.
- `fs\SDL_RenamePath` — Rename a file or directory.
- `fs\SDL_RenameStoragePath` — Rename a file or directory in a writable storage container.
- `fs\apr_filepath_encoding` — Determine the encoding used internally by the FilePath functions
- `fs\apr_filepath_get`
- `fs\apr_filepath_list_merge` — Merge a list of search path components into a single search path
- `fs\apr_filepath_list_split` — Split a search path into separate components
- `fs\apr_filepath_merge` — Merge additional file path onto the previously processed rootpath
- `fs\apr_filepath_root` — Extract the rootpath from the given filepath
- `fs\apr_filepath_set` — Set the default file path (for relative file names)

<a id="purpose-directories"></a>
## Directories and traversal

Create a directory, open it for iteration or enumerate it through a callback. Read entry information before the next step when the chosen interface reuses its buffer.

- `fs\SDL_CreateDirectory` — Create a directory, and any missing parent directories.
- `fs\SDL_CreateStorageDirectory` — Create a directory in a writable storage container.
- `fs\SDL_EnumerateDirectory` — Enumerate a directory through a callback function.
- `fs\SDL_EnumerateStorageDirectory` — Enumerate a directory in a storage container through a callback function.
- `fs\SDL_GetCurrentDirectory` — Get what the system believes is the "current working directory."
- `fs\SDL_GlobDirectory` — Enumerate a directory tree, filtered by pattern, and return a list.
- `fs\SDL_GlobStorageDirectory` — Enumerate a directory tree, filtered by pattern, and return a list.
- `fs\SPIFFS_open_by_dirent` — Opens a file by given dir entry.
- `fs\apr_dir_close` — close the specified directory.
- `fs\apr_dir_make` — Create a new directory on the file system.
- `fs\apr_dir_make_recursive` — Creates a new directory on the file system, but behaves like 'mkdir -p'.
- `fs\apr_dir_open` — Open the specified directory.
- `fs\apr_dir_read` — Read the next entry from the specified directory.
- `fs\apr_dir_remove` — Remove directory from the file system.
- `fs\apr_dir_rewind` — Rewind the directory to the first entry.
- `fs\apr_temp_dir_get` — Find an existing directory suitable as a temporary storage location.
- `fs\f_chdir`
- `fs\f_chdrive`
- `fs\f_findfirst`
- `fs\f_findnext`
- `fs\f_mkdir`
- `fs\lfs_dir_close`
- `fs\lfs_dir_open`
- `fs\lfs_dir_read`
- `fs\lfs_dir_rewind`
- `fs\lfs_dir_seek`
- `fs\lfs_dir_tell`
- `fs\lfs_mkdir`

<a id="purpose-handles"></a>
## Opening and closing

Opening associates a path and access mode with a handle. Files, directories and storage objects have different types and close operations; finish dependent reads and writes before closing.

### Standard I/O streams and pipes

- `fs\apr_file_namedpipe_create` — Create a named pipe.
- `fs\apr_file_open_flags_stderr` — open standard error as an apr file pointer, with flags.
- `fs\apr_file_open_flags_stdin` — open standard input as an apr file pointer, with flags.
- `fs\apr_file_open_flags_stdout` — open standard output as an apr file pointer, with flags.
- `fs\apr_file_open_stderr` — Open standard error as an apr file pointer.
- `fs\apr_file_open_stdin` — open standard input as an apr file pointer.
- `fs\apr_file_open_stdout` — open standard output as an apr file pointer.
- `fs\apr_file_pipe_create`
- `fs\apr_file_pipe_create_ex` — Create an anonymous pipe which portably supports async timeout options.
- `fs\apr_file_pipe_create_pools` — Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool.
- `fs\gb_file_get_standard`

### Storage objects and system directories

- `fs\SDL_CloseStorage` — Closes and frees a storage container.
- `fs\SDL_GetUserFolder` — Finds the most suitable user folder for a specific purpose.
- `fs\SDL_OpenFileStorage` — Opens up a container for local filesystem storage.
- `fs\SDL_OpenStorage` — Opens up a container using a client-provided storage interface.
- `fs\SDL_OpenTitleStorage` — Opens up a read-only container for the application's filesystem.
- `fs\SDL_OpenUserStorage` — Opens up a container for a user's unique read/write filesystem.

### Opening, creating, closing and duplicating handles

- `fs\SPIFFS_close`
- `fs\SPIFFS_closedir` — Closes a directory stream
- `fs\SPIFFS_creat` — Creates a new file.
- `fs\SPIFFS_open` — Opens/creates a file.
- `fs\SPIFFS_open_by_page` — Opens a file by given page index.
- `fs\SPIFFS_opendir` — Opens a directory stream corresponding to the given name.
- `fs\apr_file_close` — Close the specified file.
- `fs\apr_file_dup` — Duplicate the specified file descriptor.
- `fs\apr_file_dup2` — Duplicate the specified file descriptor and close the original
- `fs\apr_file_mktemp` — Open a temporary file
- `fs\apr_file_open` — Open the specified file.
- `fs\f_close`
- `fs\f_closedir`
- `fs\f_open`
- `fs\f_opendir`
- `fs\gb_file_close`
- `fs\gb_file_create`
- `fs\gb_file_open`
- `fs\gb_file_open_mode`
- `fs\lfs_file_close`
- `fs\lfs_file_open`
- `fs\lfs_file_opencfg`

### Buffers, properties and supporting operations

- `fs\SPIFFS_set_file_callback_func` — Registers a callback function that keeps track on operations on file headers.
- `fs\apr_file_append` — Append the specified file to another file.
- `fs\apr_file_attrs_set` — Set attributes of the specified file.
- `fs\apr_file_buffer_set` — Give the specified apr file handle a new buffer
- `fs\apr_file_data_get`
- `fs\apr_file_data_set` — Set the data associated with the current file.
- `fs\apr_file_flags_get` — Retrieve the flags that were passed into apr_file_open() when the file was opened.
- `fs\apr_file_name_get`
- `fs\apr_file_perms_set` — set the specified file's permission bits.
- `fs\apr_file_setaside` — Move the specified file descriptor to a new pool
- `fs\apr_file_trunc` — Truncate the file's length to the specified offset
- `fs\f_fdisk`
- `fs\f_setcp`
- `fs\gb_file_free_contents`
- `fs\gb_file_has_changed`
- `fs\gb_file_move`
- `fs\gb_file_name`
- `fs\gb_file_new`
- `fs\gb_file_skip`

<a id="purpose-reading"></a>
## Reading and seeking

Track the actual number of bytes read, which can be less than requested. Seeking changes the current file position; end of file and errors are checked according to the selected API.

- `fs\SDL_ReadStorageFile`
- `fs\SDL_StorageReady` — Checks if the storage container is ready to use.
- `fs\SPIFFS_eof` — Check if EOF reached.
- `fs\SPIFFS_lseek` — Moves the read/write file offset.
- `fs\SPIFFS_read` — Reads from given filehandle.
- `fs\SPIFFS_readdir` — Reads a directory into given spifs_dirent struct.
- `fs\SPIFFS_tell` — Get position in file.
- `fs\apr_file_eof` — Are we at the end of the file
- `fs\apr_file_getc` — Read a character from the specified file.
- `fs\apr_file_gets` — Read a line from the specified file
- `fs\apr_file_read` — Read data from the specified file.
- `fs\apr_file_read_full` — Read data from the specified file, ensuring that the buffer is filled before returning.
- `fs\apr_file_seek` — Move the read/write file offset to a specified byte within a file.
- `fs\apr_file_ungetc` — Put a character back onto a specified stream.
- `fs\f_getcwd`
- `fs\f_gets`
- `fs\f_lseek`
- `fs\f_read`
- `fs\f_readdir`
- `fs\gb_file_read`
- `fs\gb_file_read_at`
- `fs\gb_file_read_at_check`
- `fs\gb_file_read_contents`
- `fs\gb_file_seek`
- `fs\gb_file_seek_to_end`
- `fs\gb_file_tell`
- `fs\lfs_file_read`
- `fs\lfs_file_rewind`
- `fs\lfs_file_seek`
- `fs\lfs_file_tell`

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

- `fs\SDL_CopyFile`
- `fs\SDL_CopyStorageFile` — Copy a file in a writable storage container.
- `fs\SDL_WriteStorageFile` — Synchronously write a file from client memory into a storage container.
- `fs\SPIFFS_fflush` — Flushes all pending write operations from cache for given file
- `fs\SPIFFS_fremove` — Removes a file by filehandle
- `fs\SPIFFS_ftruncate` — Truncates a file at given size
- `fs\SPIFFS_remove` — Removes a file by path
- `fs\SPIFFS_rename`
- `fs\SPIFFS_write` — Writes to given filehandle.
- `fs\apr_file_copy` — Copy the specified file to another file.
- `fs\apr_file_datasync` — Transfer all file modified data to disk.
- `fs\apr_file_flush` — Flush the file's buffer.
- `fs\apr_file_link` — Create a hard link to the specified file.
- `fs\apr_file_printf` — Write a string to a file using a printf format.
- `fs\apr_file_putc` — Write a character into the specified file.
- `fs\apr_file_puts` — Write the string into the specified file.
- `fs\apr_file_remove` — Delete the specified file.
- `fs\apr_file_rename` — Rename the specified file.
- `fs\apr_file_sync` — Transfer all file modified data and metadata to disk.
- `fs\apr_file_write` — Write data to the specified file.
- `fs\apr_file_write_full` — Write data to the specified file, ensuring that all of the data is written before returning.
- `fs\apr_file_writev` — Write data from iovec array to the specified file.
- `fs\apr_file_writev_full` — Write data from iovec array to the specified file, ensuring that all of the data is written before returning.
- `fs\f_expand`
- `fs\f_forward`
- `fs\f_printf`
- `fs\f_putc`
- `fs\f_puts`
- `fs\f_rename`
- `fs\f_sync`
- `fs\f_truncate`
- `fs\f_unlink`
- `fs\f_write`
- `fs\gb_file_copy`
- `fs\gb_file_remove`
- `fs\gb_file_truncate`
- `fs\gb_file_write`
- `fs\gb_file_write_at`
- `fs\gb_file_write_at_check`
- `fs\lfs_file_sync`
- `fs\lfs_file_truncate`
- `fs\lfs_file_write`
- `fs\lfs_remove`
- `fs\lfs_removeattr`
- `fs\lfs_rename`

<a id="purpose-metadata"></a>
## File attributes, permissions and metadata

Metadata describes file size, type, permissions and timestamps. Locks control shared access, while buffer information applies to an open handle.

- `fs\SDL_GetStorageFileSize` — Query the size of a file within a storage container.
- `fs\SPIFFS_fstat` — Gets file status by filehandle
- `fs\SPIFFS_fupdate_meta` — Updates file's metadata
- `fs\SPIFFS_info`
- `fs\SPIFFS_stat` — Gets file status by path
- `fs\SPIFFS_update_meta` — Updates file's metadata
- `fs\apr_file_buffer_size_get` — Get the size of any buffer for the specified apr file handle
- `fs\apr_file_info_get` — get the specified file's stats.
- `fs\apr_file_lock` — Establish a lock on the specified, open file.
- `fs\apr_file_mtime_set` — Set the mtime of the specified file.
- `fs\apr_file_pipe_timeout_get` — Get the timeout value for a pipe or manipulate the blocking state.
- `fs\apr_file_pipe_timeout_set` — Set the timeout value for a pipe or manipulate the blocking state.
- `fs\apr_file_unlock` — Remove any outstanding locks on the file.
- `fs\apr_stat` — get the specified file's stats.
- `fs\f_chmod`
- `fs\f_stat`
- `fs\f_utime`
- `fs\gb_file_exists`
- `fs\gb_file_last_write_time`
- `fs\gb_file_size`
- `fs\get_fattime`
- `fs\lfs_file_size`
- `fs\lfs_fs_size`
- `fs\lfs_fs_stat`
- `fs\lfs_getattr`
- `fs\lfs_setattr`
- `fs\lfs_stat`

<a id="purpose-support"></a>
## Buffers, memory and conversions

Helpers size descriptor and cache memory, map indexes to bytes and inspect errors. Buffer capacity and processed byte count remain separate values.

- `fs\SPIFFS_buffer_bytes_for_cache`
- `fs\SPIFFS_buffer_bytes_for_filedescs`
- `fs\SPIFFS_bytes_to_ix_map_entries` — Utility function to get number of spiffs_page_ix entries a map buffer must contain on order to map given amount of file data in bytes.
- `fs\SPIFFS_clearerr`
- `fs\SPIFFS_errno`
- `fs\SPIFFS_ix_map` — Maps the first level index lookup to a given memory map.
- `fs\SPIFFS_ix_map_entries_to_bytes` — Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs_page_ix entries.
- `fs\SPIFFS_ix_remap` — Moves the offset for the index map given in function SPIFFS_ix_map.
- `fs\SPIFFS_ix_unmap` — Unmaps the index lookup from this filehandle.
- `fs\ff_memalloc`
- `fs\ff_memfree`
- `fs\ff_mutex_create`
- `fs\ff_mutex_delete`
- `fs\ff_mutex_give`
- `fs\ff_mutex_take`
- `fs\ff_oem2uni`
- `fs\ff_uni2oem`
- `fs\ff_wtoupper`
- `fs\lfs_aligndown`
- `fs\lfs_alignup`
- `fs\lfs_crc`
- `fs\lfs_ctz`
- `fs\lfs_free`
- `fs\lfs_frombe32`
- `fs\lfs_fromle32`
- `fs\lfs_malloc`
- `fs\lfs_max`
- `fs\lfs_min`
- `fs\lfs_npw2`
- `fs\lfs_popc`
- `fs\lfs_scmp`
- `fs\lfs_tobe32`
- `fs\lfs_tole32`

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
