# Files and directories

Files and directories — the Apache APR, FatFs, gb, littlefs, SDL 3 and SPIFFS libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `fs`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lmx) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L2496) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lmx) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L6) | Portable files and directories, buffering, locking and metadata. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L4010) | Platform directories and file access through the storage interface. |
| FatFs | [Help](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L1467) | FAT filesystem implementation over an application-supplied block-device interface. |
| littlefs | [Help](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L3051) | A small power-loss-resilient filesystem whose metadata uses an incremental CRC helper. |
| SPIFFS | [Help](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L4596) | A small flash filesystem with application-owned flash callbacks and file descriptors. |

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

- [`fs\GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L5493) — Queries the remaining space in a storage container.
- [`fs\SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L5509) — Runs a consistency check on given filesystem.
- [`fs\SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L5517) — Formats the entire file system.
- [`fs\SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L5522) — Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks.
- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L5523) — Tries to find a block where most or all pages are deleted, and erase that block if found.
- [`fs\SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L5530) — Initializes the file system dynamic parameters and mounts the filesystem.
- [`fs\SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L5531)
- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L5536)
- [`fs\SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L5544) — Unmounts the file system.
- [`fs\SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L5546) — Prints out a visualization of the filesystem.
- [`fs\disk_initialize`](../../docs/core_catalog/bindings/fs.lm2#L5557)
- [`fs\disk_ioctl`](../../docs/core_catalog/bindings/fs.lm2#L5558)
- [`fs\disk_read`](../../docs/core_catalog/bindings/fs.lm2#L5559)
- [`fs\disk_status`](../../docs/core_catalog/bindings/fs.lm2#L5560)
- [`fs\disk_write`](../../docs/core_catalog/bindings/fs.lm2#L5561)
- [`fs\f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L5573)
- [`fs\f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L5574)
- [`fs\f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L5578)
- [`fs\f_mount`](../../docs/core_catalog/bindings/fs.lm2#L5579)
- [`fs\f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L5589)
- [`fs\lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L5707)
- [`fs\lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L5711)
- [`fs\lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L5712)
- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L5713)
- [`fs\lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L5716)
- [`fs\lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L5720)
- [`fs\lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L5723)
- [`fs\lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L5734)

<a id="purpose-paths"></a>
## Paths and file names

A path locates a file relative to a current directory, root or selected storage. System-path lookup and renaming use the corresponding platform API.

| Arguments | Meaning and use |
| --- | --- |
| `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `newpath`, `oldpath`, `filepath` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `p`, `flags`, `liststr`, `pathelts`, `rootpath`, `addpath`, `org`, `app` | Path components, root and appended part, or organization/application for a system directory. Flags/style controls normalization and path syntax. |

- [`fs\GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L5487) — Get the directory where the application was run from.
- [`fs\GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L5489) — Get information about a filesystem path.
- [`fs\GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L5490) — Get the user-and-app-specific path where files can be written.
- [`fs\GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L5492) — Get information about a filesystem path in a storage container.
- [`fs\RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L5502) — Remove a file or an empty directory.
- [`fs\RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L5503) — Remove a file or an empty directory in a writable storage container.
- [`fs\RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L5504) — Rename a file or directory.
- [`fs\RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L5505) — Rename a file or directory in a writable storage container.
- [`fs\filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L5678) — Determine the encoding used internally by the FilePath functions
- [`fs\filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L5679)
- [`fs\filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L5680) — Merge a list of search path components into a single search path
- [`fs\filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L5681) — Split a search path into separate components
- [`fs\filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L5682) — Merge additional file path onto the previously processed rootpath
- [`fs\filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L5683) — Extract the rootpath from the given filepath
- [`fs\filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L5684) — Set the default file path (for relative file names)

<a id="purpose-directories"></a>
## Directories and traversal

Create a directory, open it for iteration or enumerate it through a callback. Read entry information before the next step when the chosen interface reuses its buffer.

| Arguments | Meaning and use |
| --- | --- |
| `lfs`, `dir`, `storage`, `dp`, `fs` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `dirname` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `pattern`, `callback`, `userdata`, `fno`, `count`, `perm`, `e`, `info` | An entry pattern, traversal callback and entry information. Wanted selects metadata fields; off is the directory position, and perm/mode sets new-directory permissions. |

- [`fs\CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L5483) — Create a directory, and any missing parent directories.
- [`fs\CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L5484) — Create a directory in a writable storage container.
- [`fs\EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L5485) — Enumerate a directory through a callback function.
- [`fs\EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L5486) — Enumerate a directory in a storage container through a callback function.
- [`fs\GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L5488) — Get what the system believes is the "current working directory."
- [`fs\GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L5495) — Enumerate a directory tree, filtered by pattern, and return a list.
- [`fs\GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L5496) — Enumerate a directory tree, filtered by pattern, and return a list.
- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L5533) — Opens a file by given dir entry.
- [`fs\dir_close`](../../docs/core_catalog/bindings/fs.lm2#L5550) — close the specified directory.
- [`fs\dir_make`](../../docs/core_catalog/bindings/fs.lm2#L5551) — Create a new directory on the file system.
- [`fs\dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L5552) — Creates a new directory on the file system, but behaves like 'mkdir -p'.
- [`fs\dir_open`](../../docs/core_catalog/bindings/fs.lm2#L5553) — Open the specified directory.
- [`fs\dir_read`](../../docs/core_catalog/bindings/fs.lm2#L5554) — Read the next entry from the specified directory.
- [`fs\dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L5555) — Remove directory from the file system.
- [`fs\dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L5556) — Rewind the directory to the first entry.
- [`fs\temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L5736) — Find an existing directory suitable as a temporary storage location.
- [`fs\f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L5562)
- [`fs\f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L5563)
- [`fs\f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L5569)
- [`fs\f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L5570)
- [`fs\f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L5577)
- [`fs\lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L5690)
- [`fs\lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L5691)
- [`fs\lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L5692)
- [`fs\lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L5693)
- [`fs\lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L5694)
- [`fs\lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L5695)
- [`fs\lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L5722)

<a id="purpose-handles"></a>
## Opening and closing

Opening associates a path and access mode with a handle. Files, directories and storage objects have different types and close operations; finish dependent reads and writes before closing.

### Standard I/O streams and pipes

| Arguments | Meaning and use |
| --- | --- |
| `thefile` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `filename` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `pool`, `in`, `out`, `flags`, `blocking`, `std`, `pool_in`, `pool_out` | Pipe ends, blocking mode and the selected standard stream. Memory pools control APR handle lifetime. |

- [`fs\file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L5635) — Create a named pipe.
- [`fs\file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L5638) — open standard error as an apr file pointer, with flags.
- [`fs\file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L5639) — open standard input as an apr file pointer, with flags.
- [`fs\file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L5640) — open standard output as an apr file pointer, with flags.
- [`fs\file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L5642) — Open standard error as an apr file pointer.
- [`fs\file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L5643) — open standard input as an apr file pointer.
- [`fs\file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L5644) — open standard output as an apr file pointer.
- [`fs\file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L5646)
- [`fs\file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L5647) — Create an anonymous pipe which portably supports async timeout options.
- [`fs\file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L5648) — Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool.
- [`fs\file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L5622)

### Storage objects and system directories

| Arguments | Meaning and use |
| --- | --- |
| `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `props`, `iface`, `userdata`, `override`, `org`, `app`, `folder` | SDL storage settings, interface implementation and its userdata. Org/app selects application storage; folder selects a system directory. |

- [`fs\CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L5480) — Closes and frees a storage container.
- [`fs\GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L5494) — Finds the most suitable user folder for a specific purpose.
- [`fs\OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L5497) — Opens up a container for local filesystem storage.
- [`fs\OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L5498) — Opens up a container using a client-provided storage interface.
- [`fs\OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L5499) — Opens up a read-only container for the application's filesystem.
- [`fs\OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L5500) — Opens up a container for a user's unique read/write filesystem.

### Opening, creating, closing and duplicating handles

| Arguments | Meaning and use |
| --- | --- |
| `file`, `fs`, `lfs`, `fp`, `dp`, `fh` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filename`, `fname`, `name` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `mode`, `flags`, `new_file`, `old_file`, `flag`, `perm`, `newf`, `templ` | Open mode/permissions, source/new handles for duplication, a temporary-name template and file-buffer configuration. |

- [`fs\SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L5511)
- [`fs\SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L5512) — Closes a directory stream
- [`fs\SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L5513) — Creates a new file.
- [`fs\SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L5532) — Opens/creates a file.
- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L5534) — Opens a file by given page index.
- [`fs\SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L5535) — Opens a directory stream corresponding to the given name.
- [`fs\file_close`](../../docs/core_catalog/bindings/fs.lm2#L5609) — Close the specified file.
- [`fs\file_dup`](../../docs/core_catalog/bindings/fs.lm2#L5615) — Duplicate the specified file descriptor.
- [`fs\file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L5616) — Duplicate the specified file descriptor and close the original
- [`fs\file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L5630) — Open a temporary file
- [`fs\file_open`](../../docs/core_catalog/bindings/fs.lm2#L5637) — Open the specified file.
- [`fs\f_close`](../../docs/core_catalog/bindings/fs.lm2#L5565)
- [`fs\f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L5566)
- [`fs\f_open`](../../docs/core_catalog/bindings/fs.lm2#L5580)
- [`fs\f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L5581)
- [`fs\gb\file_close`](../../docs/core_catalog/bindings/fs.lm2#L3024)
- [`fs\file_create`](../../docs/core_catalog/bindings/fs.lm2#L5611)
- [`fs\gb\file_open`](../../docs/core_catalog/bindings/fs.lm2#L3035)
- [`fs\file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L5641)
- [`fs\lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L5696)
- [`fs\lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L5697)
- [`fs\lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L5698)

### Buffers, properties and supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `file`, `thefile`, `fs`, `fp`, `fd` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `fname`, `filename`, `from_path`, `to_path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `data`, `key`, `perms`, `buffer`, `bufsize`, `cleanup`, `attributes`, `attr_mask` | File buffering/user data, cleanup/event callback, permissions and an attribute-change mask. Offset/bytes specifies a position change. |

- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L5541) — Registers a callback function that keeps track on operations on file headers.
- [`fs\file_append`](../../docs/core_catalog/bindings/fs.lm2#L5605) — Append the specified file to another file.
- [`fs\file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L5606) — Set attributes of the specified file.
- [`fs\file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L5607) — Give the specified apr file handle a new buffer
- [`fs\file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L5612)
- [`fs\file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L5613) — Set the data associated with the current file.
- [`fs\file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L5619) — Retrieve the flags that were passed into apr_file_open() when the file was opened.
- [`fs\file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L5634)
- [`fs\file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L5645) — set the specified file's permission bits.
- [`fs\file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L5663) — Move the specified file descriptor to a new pool
- [`fs\file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L5668) — Truncate the file's length to the specified offset
- [`fs\f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L5568)
- [`fs\f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L5588)
- [`fs\file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L5621)
- [`fs\file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L5625)
- [`fs\file_move`](../../docs/core_catalog/bindings/fs.lm2#L5631)
- [`fs\file_name`](../../docs/core_catalog/bindings/fs.lm2#L5633)
- [`fs\file_new`](../../docs/core_catalog/bindings/fs.lm2#L5636)
- [`fs\file_skip`](../../docs/core_catalog/bindings/fs.lm2#L5665)

<a id="purpose-reading"></a>
## Reading and seeking

Track the actual number of bytes read, which can be less than requested. Seeking changes the current file position; end of file and errors are checked according to the selected API.

| Arguments | Meaning and use |
| --- | --- |
| `file`, `thefile`, `fs`, `lfs`, `fh`, `fp`, `storage`, `dp` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filepath` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `buffer`, `size`, `len`, `buf`, `buff`, `nbytes`, `bytes_read`, `destination` | Destination buffer and requested byte count. Bytes_read/br or the API’s counter receives the actual count, which can be smaller than requested. |
| `offset`, `whence`, `ch`, `offs`, `off`, `ofs`, `fptr`, `where` | Seek offset and origin, or storage for one character. Zero_terminate requests NUL termination in the corresponding string-reading variant. |

- [`fs\ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L5501)
- [`fs\StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L5548) — Checks if the storage container is ready to use.
- [`fs\SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L5514) — Check if EOF reached.
- [`fs\SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L5529) — Moves the read/write file offset.
- [`fs\SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L5537) — Reads from given filehandle.
- [`fs\SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L5538) — Reads a directory into given spifs_dirent struct.
- [`fs\SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L5543) — Get position in file.
- [`fs\file_eof`](../../docs/core_catalog/bindings/fs.lm2#L5617) — Are we at the end of the file
- [`fs\file_getc`](../../docs/core_catalog/bindings/fs.lm2#L5623) — Read a character from the specified file.
- [`fs\file_gets`](../../docs/core_catalog/bindings/fs.lm2#L5624) — Read a line from the specified file
- [`fs\file_read`](../../docs/core_catalog/bindings/fs.lm2#L5654) — Read data from the specified file.
- [`fs\file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L5658) — Read data from the specified file, ensuring that the buffer is filled before returning.
- [`fs\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L5661) — Move the read/write file offset to a specified byte within a file.
- [`fs\file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L5670) — Put a character back onto a specified stream.
- [`fs\f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L5572)
- [`fs\f_gets`](../../docs/core_catalog/bindings/fs.lm2#L5575)
- [`fs\f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L5576)
- [`fs\f_read`](../../docs/core_catalog/bindings/fs.lm2#L5585)
- [`fs\f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L5586)
- [`fs\gb\file_read`](../../docs/core_catalog/bindings/fs.lm2#L3037)
- [`fs\file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L5655)
- [`fs\file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L5656)
- [`fs\file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L5657)
- [`fs\gb\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3042)
- [`fs\file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L5662)
- [`fs\file_tell`](../../docs/core_catalog/bindings/fs.lm2#L5667)
- [`fs\lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L5699)
- [`fs\lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L5700)
- [`fs\lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L5701)
- [`fs\lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L5704)

<a id="example-capi_5066c634cb8c45e1"></a>
### Example: `fs\SPIFFS_read`

Read a fixture file containing the three bytes LMX and obtain a native byte count of 3.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: fs\spiffs\prepared\SPIFFS_read(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx#L64) · [LMX test](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lmx#L90)

<a id="example-capi_59fbb6e1ff4223b9"></a>
### Example: `fs\f_read`

Read a three-byte file LMX using a four-byte destination, checking FR_OK and the three-byte output count.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: fs\fatfs\prepared\f_read(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx#L65) · [LMX test](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lmx#L96)

<a id="purpose-writing"></a>
## Writing and modifying files

Writing transfers bytes to a file and reports its result. Flush or sync persists buffered changes; truncation, renaming and removal are separate operations.

| Arguments | Meaning and use |
| --- | --- |
| `thefile`, `file`, `fp`, `fs`, `lfs`, `fh`, `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `oldpath`, `newpath`, `from_path`, `to_path`, `filename` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `size`, `buffer`, `nbytes`, `buf`, `bytes_written`, `vec`, `nvec`, `source` | Source bytes and count; bytes_written/bf receives the actual count written. Vec/nvec supplies a buffer array for writev. |
| `str`, `offset`, `varargs`, `fsz`, `new_size`, `format`, `ch` | Write position or a new file size; format/varargs and str/ch supplies formatted text, a string or a character. |

- [`fs\CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L5481)
- [`fs\CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L5482) — Copy a file in a writable storage container.
- [`fs\WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L5549) — Synchronously write a file from client memory into a storage container.
- [`fs\SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L5516) — Flushes all pending write operations from cache for given file
- [`fs\SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L5518) — Removes a file by filehandle
- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L5520) — Truncates a file at given size
- [`fs\SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L5539) — Removes a file by path
- [`fs\SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L5540)
- [`fs\SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L5547) — Writes to given filehandle.
- [`fs\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L5610) — Copy the specified file to another file.
- [`fs\file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L5614) — Transfer all file modified data to disk.
- [`fs\file_flush`](../../docs/core_catalog/bindings/fs.lm2#L5620) — Flush the file's buffer.
- [`fs\file_link`](../../docs/core_catalog/bindings/fs.lm2#L5628) — Create a hard link to the specified file.
- [`fs\file_printf`](../../docs/core_catalog/bindings/fs.lm2#L5651) — Write a string to a file using a printf format.
- [`fs\file_putc`](../../docs/core_catalog/bindings/fs.lm2#L5652) — Write a character into the specified file.
- [`fs\file_puts`](../../docs/core_catalog/bindings/fs.lm2#L5653) — Write the string into the specified file.
- [`fs\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L5659) — Delete the specified file.
- [`fs\file_rename`](../../docs/core_catalog/bindings/fs.lm2#L5660) — Rename the specified file.
- [`fs\file_sync`](../../docs/core_catalog/bindings/fs.lm2#L5666) — Transfer all file modified data and metadata to disk.
- [`fs\file_write`](../../docs/core_catalog/bindings/fs.lm2#L5672) — Write data to the specified file.
- [`fs\file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L5675) — Write data to the specified file, ensuring that all of the data is written before returning.
- [`fs\file_writev`](../../docs/core_catalog/bindings/fs.lm2#L5676) — Write data from iovec array to the specified file.
- [`fs\file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L5677) — Write data from iovec array to the specified file, ensuring that all of the data is written before returning.
- [`fs\f_expand`](../../docs/core_catalog/bindings/fs.lm2#L5567)
- [`fs\f_forward`](../../docs/core_catalog/bindings/fs.lm2#L5571)
- [`fs\f_printf`](../../docs/core_catalog/bindings/fs.lm2#L5582)
- [`fs\f_putc`](../../docs/core_catalog/bindings/fs.lm2#L5583)
- [`fs\f_puts`](../../docs/core_catalog/bindings/fs.lm2#L5584)
- [`fs\f_rename`](../../docs/core_catalog/bindings/fs.lm2#L5587)
- [`fs\f_sync`](../../docs/core_catalog/bindings/fs.lm2#L5591)
- [`fs\f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L5592)
- [`fs\f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L5593)
- [`fs\f_write`](../../docs/core_catalog/bindings/fs.lm2#L5595)
- [`fs\gb\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L3025)
- [`fs\gb\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L3041)
- [`fs\file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L5669)
- [`fs\gb\file_write`](../../docs/core_catalog/bindings/fs.lm2#L3048)
- [`fs\file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L5673)
- [`fs\file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L5674)
- [`fs\lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L5703)
- [`fs\lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L5705)
- [`fs\lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L5706)
- [`fs\lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L5726)
- [`fs\lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L5727)
- [`fs\lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L5728)

<a id="purpose-metadata"></a>
## File attributes, permissions and metadata

Metadata describes file size, type, permissions and timestamps. Locks control shared access, while buffer information applies to an open handle.

| Arguments | Meaning and use |
| --- | --- |
| `lfs`, `fs`, `thefile`, `file`, `fh`, `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filepath`, `fname`, `name` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `finfo`, `fno`, `meta`, `wanted`, `timeout`, `buffer`, `size`, `info` | File metadata/attributes and requested-field mask; mtime sets modification time, and total/used receives storage capacity/usage. |

- [`fs\GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L5491) — Query the size of a file within a storage container.
- [`fs\SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L5519) — Gets file status by filehandle
- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L5521) — Updates file's metadata
- [`fs\SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L5524)
- [`fs\SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L5542) — Gets file status by path
- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L5545) — Updates file's metadata
- [`fs\file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L5608) — Get the size of any buffer for the specified apr file handle
- [`fs\file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L5626) — get the specified file's stats.
- [`fs\file_lock`](../../docs/core_catalog/bindings/fs.lm2#L5629) — Establish a lock on the specified, open file.
- [`fs\file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L5632) — Set the mtime of the specified file.
- [`fs\file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L5649) — Get the timeout value for a pipe or manipulate the blocking state.
- [`fs\file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L5650) — Set the timeout value for a pipe or manipulate the blocking state.
- [`fs\file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L5671) — Remove any outstanding locks on the file.
- [`fs\stat`](../../docs/core_catalog/bindings/fs.lm2#L5735) — get the specified file's stats.
- [`fs\f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L5564)
- [`fs\f_stat`](../../docs/core_catalog/bindings/fs.lm2#L5590)
- [`fs\f_utime`](../../docs/core_catalog/bindings/fs.lm2#L5594)
- [`fs\file_exists`](../../docs/core_catalog/bindings/fs.lm2#L5618)
- [`fs\file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L5627)
- [`fs\file_size`](../../docs/core_catalog/bindings/fs.lm2#L5664)
- [`fs\get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L5685)
- [`fs\lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L5702)
- [`fs\lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L5714)
- [`fs\lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L5715)
- [`fs\lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L5717)
- [`fs\lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L5730)
- [`fs\lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L5731)

<a id="purpose-support"></a>
## Buffers, memory and conversions

Helpers size descriptor and cache memory, map indexes to bytes and inspect errors. Buffer capacity and processed byte count remain separate values.

| Arguments | Meaning and use |
| --- | --- |
| `fs`, `fh` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `a`, `b`, `cp`, `uni`, `alignment`, `size`, `oem`, `num_pages` | Support-memory size/alignment, page map and byte range, or a code-page character to convert. CRC takes bytes and prior checksum state. |

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L5506)
- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L5507)
- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L5508) — Utility function to get number of spiffs_page_ix entries a map buffer must contain on order to map given amount of file data in bytes.
- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L5510)
- [`fs\SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L5515)
- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L5525) — Maps the first level index lookup to a given memory map.
- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L5526) — Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs_page_ix entries.
- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L5527) — Moves the offset for the index map given in function SPIFFS_ix_map.
- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L5528) — Unmaps the index lookup from this filehandle.
- [`fs\ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L5596)
- [`fs\ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L5597)
- [`fs\ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L5598)
- [`fs\ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L5599)
- [`fs\ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L5600)
- [`fs\ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L5601)
- [`fs\ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L5602)
- [`fs\ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L5603)
- [`fs\ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L5604)
- [`fs\lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L5686)
- [`fs\lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L5687)
- [`fs\lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L5688)
- [`fs\lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L5689)
- [`fs\lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L5708)
- [`fs\lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L5709)
- [`fs\lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L5710)
- [`fs\lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L5718)
- [`fs\lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L5719)
- [`fs\lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L5721)
- [`fs\lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L5724)
- [`fs\lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L5725)
- [`fs\lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L5729)
- [`fs\lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L5732)
- [`fs\lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L5733)

<a id="example-capi_f288d7d026fe4d39"></a>
### Example: `fs\lfs_crc`

Update a CRC initialized to 0xffffffff with ASCII 123456789; retain the uncomplemented accumulator.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: fs\littlefs\prepared\lfs_crc(request := activeRequest)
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

[LMX example](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx#L55) · [LMX test](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lmx#L71)

[All operator groups](../operators.en.md)
