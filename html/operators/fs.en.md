# Files and directories

Files and directories — the Apache APR, FatFs, gb, littlefs, SDL 3 and SPIFFS libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `fs`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) · [Example](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#example) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L2064) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_apr.md#example) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L9) | Portable files and directories, buffering, locking and metadata. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L3366) | Platform directories and file access through the storage interface. |
| FatFs | [Help](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#example) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L1269) | FAT filesystem implementation over an application-supplied block-device interface. |
| littlefs | [Help](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#example) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L2571) | A small power-loss-resilient filesystem whose metadata uses an incremental CRC helper. |
| SPIFFS | [Help](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2) · [Example](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#example) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L3893) | A small flash filesystem with application-owned flash callbacks and file descriptors. |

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

- [`fs\GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3819)

  Queries the remaining space in a storage container.

  **Result:** the amount of remaining space, in bytes.

  **Call shape [`SDL_GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3819):**

  ```lm2
  fs\sdl\GetStorageSpaceRemaining(input_storage)
  ```

  <a id="worked-capi_d9830a7767881e7f"></a>
  **LMX example · `SDL_GetStorageSpaceRemaining`**

  Collect the inputs of `GetStorageSpaceRemaining` in one method description.

  ```lm2
  ReadGetStorageSpaceRemaining:
      @fs\sdl\SDL_Storage: storage
      return: fs\sdl\Uint64
      run:
          return: fs\sdl\GetStorageSpaceRemaining(storage)
  ```

  Calling `run` yields a `Uint64` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_StorageReady
  sa: SDL_WriteStorageFile

  </details>

  **C implementation:** [SDL_storage.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-412)

  Source: [SDL_storage.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-627) · [LMX adapter: fs.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3812) · [SDL_storage.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-638) · [LMX adapter: fs.lm2:3812](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3812)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9830a7767881e7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetStorageSpaceRemaining](https://wiki.libsdl.org/SDL3/SDL_GetStorageSpaceRemaining) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4392)

  Runs a consistency check on given filesystem.

  **Call shape [`SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4392):**

  ```lm2
  fs\spiffs\SPIFFS_check(input_fs)
  ```

  **C implementation:** [spiffs_hydrogen.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1147)

  Source: [spiffs.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-601) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386) · [spiffs.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-605) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_031d6b881f475947).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:605 (spiffs: SPIFFS_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-605) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386)

- [`fs\SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4404)

  Formats the entire file system. All data will be lost. The filesystem must not be mounted when calling this.

  **Call shape [`SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4404):**

  ```lm2
  fs\spiffs\SPIFFS_format(input_fs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NB: formatting is awkward. Due to backwards compatibility, SPIFFS_mount
  MUST be called prior to formatting in order to configure the filesystem.
  If SPIFFS_mount succeeds, SPIFFS_unmount must be called before calling
  SPIFFS_format.
  If SPIFFS_mount fails, SPIFFS_format can be called directly without calling
  SPIFFS_unmount first.

  </details>

  **C implementation:** [spiffs_hydrogen.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-30)

  Source: [spiffs.h:621](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-621) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386) · [spiffs.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-634) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_dca7746b18558b3d).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:634 (spiffs: SPIFFS_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-634) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386)

- [`fs\SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4381)

  Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks. If it is physically impossible, err_no will be set to SPIFFS_ERR_FULL. If there already is this amount (or more) of free space, SPIFFS_gc will silently return. It is recommended to call SPIFFS_info before invoking this method in order to determine what amount of bytes to give.

  **Call shape [`SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4381):**

  ```lm2
  fs\spiffs\SPIFFS_gc(input_fs input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NB: the garbage collector is automatically called when spiffs needs free
  pages. The reason for this function is to give possibility to do background
  tidying when user knows the system is idle.

  Use with care.

  </details>

  **C implementation:** [spiffs_hydrogen.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1219)

  Source: [spiffs.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-667) · [LMX adapter: fs.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4370) · [spiffs.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-684) · [LMX adapter: fs.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4370)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_0174057ca7a93fa8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:684 (spiffs: SPIFFS_gc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-684) · [LMX adapter: fs.lm2:4370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4370)

- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4312)

  Tries to find a block where most or all pages are deleted, and erase that block if found. Does not care for wear levelling. Will not move pages around. If parameter max_free_pages are set to 0, only blocks with only deleted pages will be selected.

  **Call shape [`SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4312):**

  ```lm2
  fs\spiffs\SPIFFS_gc_quick(input_fs input_max_free_pages)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  NB: the garbage collector is automatically called when spiffs needs free
  pages. The reason for this function is to give possibility to do background
  tidying when user knows the system is idle.

  Use with care.

  Setting max_free_pages to anything larger than zero will eventually wear
  flash more as a block containing free pages can be erased.

  Will set err_no to SPIFFS_OK if a block was found and erased,
  SPIFFS_ERR_NO_DELETED_BLOCK if no matching block was found,
  or other error.

  </details>

  **C implementation:** [spiffs_hydrogen.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1199)

  Source: [spiffs.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-642) · [LMX adapter: fs.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4302) · [spiffs.h:665](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-665) · [LMX adapter: fs.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4302)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5c1f460d045df2e3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:665 (spiffs: SPIFFS_gc_quick)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-665) · [LMX adapter: fs.lm2:4302](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4302)

- [`fs\SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L4039)

  Initializes the file system dynamic parameters and mounts the filesystem. If SPIFFS_USE_MAGIC is enabled the mounting may fail with SPIFFS_ERR_NOT_A_FS if the flash does not contain a recognizable file system. In this case, SPIFFS_format must be called prior to remounting.

  **Call shape [`SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L4039):**

  ```lm2
  fs\spiffs\SPIFFS_mount(input_fs input_config input_work input_fd_space input_fd_space_size input_cache input_cache_size input_check_cb_f)
  ```

  **C implementation:** [spiffs_hydrogen.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-71)

  Source: [spiffs.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-376) · [LMX adapter: fs.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4017) · [spiffs.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-391) · [LMX adapter: fs.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4017)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_ba9e4ef8efb9bb83).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:391 (spiffs: SPIFFS_mount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-391) · [LMX adapter: fs.lm2:4017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4017)

- [`fs\SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4420)

  Returns nonzero if spiffs is mounted, or zero if unmounted.

  **Call shape [`SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4420):**

  ```lm2
  fs\spiffs\SPIFFS_mounted(input_fs)
  ```

  **C implementation:** [spiffs_hydrogen.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-26)

  Source: [spiffs.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-636) · [LMX adapter: fs.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4414) · [spiffs.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-640) · [LMX adapter: fs.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4414)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9f858b4a3277e95d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:640 (spiffs: SPIFFS_mounted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-640) · [LMX adapter: fs.lm2:4414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4414)

- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4458)

  Special function. This takes a spiffs config struct and returns the number of blocks this file system was formatted with. This function relies on that following info is set correctly in given config struct:

  **Call shape [`SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4458):**

  ```lm2
  fs\spiffs\SPIFFS_probe_fs(input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  phys_addr, log_page_size, and log_block_size.

  Also, hal_read_f must be set in the config struct.

  One must be sure of the correct page size and that the physical address is
  correct in the probed file system when calling this function. It is not
  checked if the phys_addr actually points to the start of the file system,
  so one might get a false positive if entering a phys_addr somewhere in the
  middle of the file system at block boundary. In addition, it is not checked
  if the page size is actually correct. If it is not, weird file system sizes
  will be returned.

  If this function detects a file system it returns the assumed file system
  size, which can be used to set the phys_size.

  Otherwise, it returns an error indicating why it is not regarded as a file
  system.

  Note: this function is not protected with SPIFFS_LOCK and SPIFFS_UNLOCK
  macros. It returns the error code directly, instead of as read by
  SPIFFS_errno.

  </details>

  **C implementation:** [spiffs_hydrogen.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-63)

  Source: [spiffs.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-343) · [LMX adapter: fs.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4451) · [spiffs.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-373) · [LMX adapter: fs.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4451)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_d2d4d784d9a22385).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:373 (spiffs: SPIFFS_probe_fs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-373) · [LMX adapter: fs.lm2:4451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4451)

- [`fs\SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4435)

  Unmounts the file system. All file handles will be flushed of any cached writes and closed.

  **Call shape [`SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4435):**

  ```lm2
  fs\spiffs\SPIFFS_unmount(input_fs)
  ```

  **C implementation:** [spiffs_hydrogen.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-155)

  Source: [spiffs.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-396) · [LMX adapter: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4424) · [spiffs.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-401) · [LMX adapter: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4424)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_bc3e2686f725ce0d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:401 (spiffs: SPIFFS_unmount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-401) · [LMX adapter: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4424)

- [`fs\SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4410)

  Prints out a visualization of the filesystem.

  **Call shape [`SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4410):**

  ```lm2
  fs\spiffs\SPIFFS_vis(input_fs)
  ```

  **C implementation:** [spiffs_hydrogen.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1430)

  Source: [spiffs.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-796) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386) · [spiffs.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-800) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9c3719bb0e0fe071).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:800 (spiffs: SPIFFS_vis)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-800) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386)

- [`fs\disk_initialize`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_294fd1e9db8023cd)

  Prototypes for disk control functions

  **Call form `disk_initialize`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-65)

  Source: [diskio.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-26) · [LMX description: storage_extra_fatfs.lmx:46](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-46) · [diskio.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-29) · [LMX description: storage_extra_fatfs.lmx:46](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-46)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_294fd1e9db8023cd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_ioctl`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f3e0a702e5211500)

  **Call form `disk_ioctl`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-202)

  Source: [diskio.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-33) · [LMX description: storage_extra_fatfs.lmx:47](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-47) · [diskio.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-205)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f3e0a702e5211500).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_read`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_53c49a3680375bd3)

  **Call form `disk_read`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-103)

  Source: [diskio.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-31) · [LMX description: storage_extra_fatfs.lmx:48](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-48) · [diskio.c:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-105)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_53c49a3680375bd3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_status`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0445fa7edc9e5266)

  **Call form `disk_status`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-27)

  Source: [diskio.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-30) · [LMX description: storage_extra_fatfs.lmx:49](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-49) · [diskio.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-28)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0445fa7edc9e5266).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_write`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_7de8397035465e24)

  **Call form `disk_write`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-153)

  Source: [diskio.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.h&lang=en#line-32) · [LMX description: storage_extra_fatfs.lmx:50](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-50) · [diskio.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-155)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_7de8397035465e24).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1805)

  Get number of free clusters on the drive

  **Call shape [`f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1805):**

  ```lm2
  fs\fatfs\f_getfree(input_path input_nclst input_fatfs)
  ```

  **C implementation:** [ff.c:4944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4944)

  Source: [ff.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-344) · [LMX adapter: fs.lm2:1795](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1795) · [ff.c:4947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4947)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_161f538904957afb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1846)

  Get volume label

  **Call shape [`f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1846):**

  ```lm2
  fs\fatfs\f_getlabel(input_path input_label input_vsn)
  ```

  **C implementation:** [ff.c:5507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5507)

  Source: [ff.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-345) · [LMX adapter: fs.lm2:1836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1836) · [ff.c:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5509)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_eeab82ac7969cd42).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1876)

  Create a FAT volume

  **Call shape [`f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1876):**

  ```lm2
  fs\fatfs\f_mkfs(input_path input_opt input_work input_len)
  ```

  **C implementation:** [ff.c:6048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6048)

  Source: [ff.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-350) · [LMX adapter: fs.lm2:1864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1864) · [ff.c:6052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6052)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_3ba4962843481532).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1654)

  Mount/Unmount a logical drive

  **Call shape [`f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1654):**

  ```lm2
  fs\fatfs\f_mount(input_fs input_path input_opt)
  ```

  **C implementation:** [ff.c:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3744)

  Source: [ff.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-349) · [LMX adapter: fs.lm2:1644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1644) · [ff.c:3745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3745)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_3d0c9226b48a115f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1941)

  Set volume label

  **Call shape [`f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1941):**

  ```lm2
  fs\fatfs\f_setlabel(input_label)
  ```

  **C implementation:** [ff.c:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5608)

  Source: [ff.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-346) · [LMX adapter: fs.lm2:1935](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1935) · [ff.c:5609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5609)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f44ffb14ab3399f1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2822)

  Format a block device with the littlefs

  **Call shape [`lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2822):**

  ```lm2
  fs\littlefs\lfs_format(input_lfs input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Requires a littlefs object and config struct. This clobbers the littlefs
  object, and does not leave the filesystem mounted. The config struct must
  be zeroed for defaults and backwards compatibility.

  Returns a negative error code on failure.

  Public API

  </details>

  **C implementation:** [lfs.c:5980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-5980)

  Source: [lfs.c:5978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-5978) · [lfs.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-477) · [LMX adapter: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d121f19bace7d4eb).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:484 (littlefs: lfs_format)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-484) · [LMX adapter: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813)

- [`fs\lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L3105)

  Attempt any janitorial work

  **Call shape [`lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L3105):**

  ```lm2
  fs\littlefs\lfs_fs_gc(input_lfs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This currently:
  1. Calls mkconsistent if not already consistent
  2. Compacts metadata > compact_thresh
  3. Populates the block allocator

  Though additional janitorial work may be added in the future.

  Calling this function is not required, but may allow the offloading of
  expensive janitorial work to a less time-critical code path.

  Returns a negative error code on failure. Accomplishing nothing is not
  an error.

  </details>

  **C implementation:** [lfs.c:6497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6497)

  Source: [lfs.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-749) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099) · [lfs.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-763) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_44fe64437205c7fa).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:763 (littlefs: lfs_fs_gc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-763) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

- [`fs\lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2795)

  Grows the filesystem to a new size, updating the superblock with the new block count.

  **Call shape [`lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2795):**

  ```lm2
  fs\littlefs\lfs_fs_grow(input_lfs input_block_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If LFS_SHRINKNONRELOCATING is defined, this function will also accept
  block_counts smaller than the current configuration, after checking
  that none of the blocks that are being removed are in use.
  Note that littlefs's pseudorandom block allocation means that
  this is very unlikely to work in the general case.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6513)

  Source: [lfs.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-767) · [LMX adapter: fs.lm2:2787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2787) · [lfs.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-777) · [LMX adapter: fs.lm2:2787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2787)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_a00f8b023b4041c8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:777 (littlefs: lfs_fs_grow)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-777) · [LMX adapter: fs.lm2:2787](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2787)

- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L3111)

  Attempt to make the filesystem consistent and ready for writing

  **Call shape [`lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L3111):**

  ```lm2
  fs\littlefs\lfs_fs_mkconsistent(input_lfs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Calling this function is not required, consistency will be implicitly
  enforced on the first operation that writes to the filesystem, but this
  function allows the work to be performed earlier and without other
  filesystem changes.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6481)

  Source: [lfs.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-737) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099) · [lfs.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-745) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_a1e4e1d35ef5a281).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:745 (littlefs: lfs_fs_mkconsistent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-745) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

- [`fs\lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2782)

  Traverse through all blocks in use by the filesystem

  **Call shape [`lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2782):**

  ```lm2
  fs\littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The provided callback will be called with each block address that is
  currently in use by the filesystem. This can be used to determine which
  blocks are in use or how much of the storage is available.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6465)

  Source: [lfs.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-727) · [LMX adapter: fs.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2772) · [lfs.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-734) · [LMX adapter: fs.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2772)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d281d61542ee7c6e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:734 (littlefs: lfs_fs_traverse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-734) · [LMX adapter: fs.lm2:2772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2772)

- [`fs\lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2809)

  Attempts to migrate a previous version of littlefs

  **Call shape [`lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2809):**

  ```lm2
  fs\littlefs\lfs_migrate(input_lfs input_cfg)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Behaves similarly to the lfs_format function. Attempts to mount
  the previous version of littlefs and update the filesystem so it can be
  mounted with the current version of littlefs.

  Requires a littlefs object and config struct. This clobbers the littlefs
  object, and does not leave the filesystem mounted. The config struct must
  be zeroed for defaults and backwards compatibility.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6529)

  Source: [lfs.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-782) · [LMX adapter: fs.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2800) · [lfs.h:793](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-793) · [LMX adapter: fs.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2800)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_be348c9b5fab59dc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:793 (littlefs: lfs_migrate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-793) · [LMX adapter: fs.lm2:2800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2800)

- [`fs\lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2830)

  Mounts a littlefs

  **Call shape [`lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2830):**

  ```lm2
  fs\littlefs\lfs_mount(input_lfs input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Requires a littlefs object and config struct. Multiple filesystems
  may be mounted simultaneously with multiple littlefs objects. Both
  lfs and config must be allocated while mounted. The config struct must
  be zeroed for defaults and backwards compatibility.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6010)

  Source: [lfs.h:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-487) · [LMX adapter: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813) · [lfs.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-495) · [LMX adapter: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_aced235de146b953).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:495 (littlefs: lfs_mount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-495) · [LMX adapter: fs.lm2:2813](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2813)

- [`fs\lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L3117)

  Unmounts a littlefs

  **Call shape [`lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L3117):**

  ```lm2
  fs\littlefs\lfs_unmount(input_lfs)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Does nothing besides releasing any allocated resources.
  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6039)

  Source: [lfs.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-497) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099) · [lfs.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-501) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d2935483c91c5e03).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:501 (littlefs: lfs_unmount)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-501) · [LMX adapter: fs.lm2:3099](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3099)

<a id="purpose-paths"></a>
## Paths and file names

A path locates a file relative to a current directory, root or selected storage. System-path lookup and renaming use the corresponding platform API.

| Arguments | Meaning and use |
| --- | --- |
| `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `newpath`, `oldpath`, `filepath` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `p`, `flags`, `liststr`, `pathelts`, `rootpath`, `addpath`, `org`, `app` | Path components, root and appended part, or organization/application for a system directory. Flags/style controls normalization and path syntax. |

- [`fs\GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3796)

  Get the directory where the application was run from.

  **Result:** an absolute path in UTF-8 encoding to the application data
  directory. NULL will be returned on error or when the platform
  doesn't implement this functionality, call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3796):**

  ```lm2
  fs\sdl\GetBasePath()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  SDL caches the result of this call internally, but the first call to this
  function is not necessarily fast, so plan accordingly.

  **macOS and iOS Specific Functionality**: If the application is in a ".app"
  bundle, this function returns the Resource directory (e.g.
  MyApp.app/Contents/Resources/). This behaviour can be overridden by adding
  a property to the Info.plist file. Adding a string key with the name
  SDL_FILESYSTEM_BASE_DIR_TYPE with a supported value will change the
  behaviour.

  Supported values for the SDL_FILESYSTEM_BASE_DIR_TYPE property (Given an
  application in /Applications/SDLApp/MyApp.app):

  - `resource`: bundle resource directory (the default). For example:
  `/Applications/SDLApp/MyApp.app/Contents/Resources`
  - `bundle`: the Bundle directory. For example:
  `/Applications/SDLApp/MyApp.app/`
  - `parent`: the containing directory of the bundle. For example:
  `/Applications/SDLApp/`

  **Android Specific Functionality**: This function returns "./", which
  allows filesystem operations to use internal storage and the asset system.

  **Nintendo 3DS Specific Functionality**: This function returns "romfs"
  directory of the application as it is uncommon to store resources outside
  the executable. As such it is not a writable directory.

  The returned path is guaranteed to end with a path separator ('\\' on
  Windows, '/' on most other platforms).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetPrefPath

  </details>

  **C implementation:** [SDL_filesystem.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-487)

  Source: [SDL_filesystem.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-57) · [LMX adapter: fs.lm2:3788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3788) · [SDL_filesystem.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-101) · [LMX adapter: fs.lm2:3788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3788)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97652b340912f89b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetBasePath](https://wiki.libsdl.org/SDL3/SDL_GetBasePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3614)

  Get information about a filesystem path.

  **Result:** true on success or false if the file doesn't exist, or another
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3614):**

  ```lm2
  fs\sdl\GetPathInfo(input_path input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Symlinks, on filesystems that support them, are always followed, so you
  will always get information on what the symlink eventually points to, and
  not the symlink itself.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-130)

  Source: [SDL_filesystem.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-456) · [LMX adapter: fs.lm2:3603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3603) · [SDL_filesystem.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-473) · [LMX adapter: fs.lm2:3603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3603)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36a89da1a90c489).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPathInfo](https://wiki.libsdl.org/SDL3/SDL_GetPathInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3506)

  Get the user-and-app-specific path where files can be written.

  **Result:** a UTF-8 string of the user directory in platform-dependent
  notation. NULL if there's a problem (creating directory failed,
  etc.). This should be freed with SDL_free() when it is no longer
  needed.

  **Call shape [`SDL_GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3506):**

  ```lm2
  fs\sdl\GetPrefPath(input_org input_app)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Get the "pref dir". This is meant to be where users can write personal
  files (preferences and save games, etc) that are specific to your
  application. This directory is unique per user, per application.

  This function will decide the appropriate location in the native
  filesystem, create the directory if necessary, and return a string of the
  absolute path to the directory in UTF-8 encoding.

  On Windows, the string might look like:

  `C:\\Users\\bob\\AppData\\Roaming\\My Company\\My Program Name\\`

  On Linux, the string might look like:

  `/home/bob/.local/share/My Program Name/`

  On macOS, the string might look like:

  `/Users/bob/Library/Application Support/My Program Name/`

  You should assume the path returned by this function is the only safe place
  to write files (and that SDL_GetBasePath(), while it might be writable, or
  even the parent of the returned path, isn't where you should be writing
  things).

  Both the org and app strings may become part of a directory name, so please
  follow these rules:

  - Try to use the same org string (_including case-sensitivity_) for all
  your applications that use this function.
  - Always use a unique app string for each one, and make sure it never
  changes for an app once you've decided on it.
  - Unicode characters are legal, as long as they are UTF-8 encoded, but...
  - ...only use letters, numbers, and spaces. Avoid punctuation like "Game
  Name 2: Bad Guy's Revenge!" ... "Game Name 2" is sufficient.

  Due to historical mistakes, `org` is allowed to be NULL or "". In such
  cases, SDL will omit the org subdirectory, including on platforms where it
  shouldn't, and including on platforms where this would make your app fail
  certification for an app store. New apps should definitely specify a real
  string for `org`.

  The returned path is guaranteed to end with a path separator ('\\' on
  Windows, '/' on most other platforms).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetBasePath

  </details>

  **C implementation:** [SDL_filesystem.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-522)

  Source: [SDL_filesystem.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-103) · [LMX adapter: fs.lm2:3497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3497) · [SDL_filesystem.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-164) · [LMX adapter: fs.lm2:3497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3497)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2af244a456a90e8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPrefPath](https://wiki.libsdl.org/SDL3/SDL_GetPrefPath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3735)

  Get information about a filesystem path in a storage container.

  **Result:** true on success or false if the file doesn't exist, or another
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3735):**

  ```lm2
  fs\sdl\GetStoragePathInfo(input_storage input_path input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **C implementation:** [SDL_storage.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-387)

  Source: [SDL_storage.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-611) · [LMX adapter: fs.lm2:3722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3722) · [SDL_storage.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-625) · [LMX adapter: fs.lm2:3722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3722)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_781a7a4ec93efa1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetStoragePathInfo](https://wiki.libsdl.org/SDL3/SDL_GetStoragePathInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3524)

  Remove a file or an empty directory.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3524):**

  ```lm2
  fs\sdl\RemovePath(input_path)
  ```

  <a id="worked-capi_c7b76c5154df8fd7"></a>
  **LMX example · `SDL_RemovePath`**

  Record the answer from `RemovePath` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\RemovePath(path)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  Directories that are not empty will fail; this function will not recursely
  delete directory trees.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-28)

  Source: [SDL_filesystem.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-371) · [LMX adapter: fs.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3510) · [SDL_filesystem.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-385) · [LMX adapter: fs.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7b76c5154df8fd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemovePath](https://wiki.libsdl.org/SDL3/SDL_RemovePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3636)

  Remove a file or an empty directory in a writable storage container.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3636):**

  ```lm2
  fs\sdl\RemoveStoragePath(input_storage input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **C implementation:** [SDL_storage.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-321)

  Source: [SDL_storage.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-567) · [LMX adapter: fs.lm2:3619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3619) · [SDL_storage.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-579) · [LMX adapter: fs.lm2:3619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f839314b14c1b49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemoveStoragePath](https://wiki.libsdl.org/SDL3/SDL_RemoveStoragePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3493)

  Rename a file or directory.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3493):**

  ```lm2
  fs\sdl\RenamePath(input_oldpath input_newpath)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the file at `newpath` already exists, it will be replaced.

  Note that this will not copy files across filesystems/drives/volumes, as
  that is a much more complicated (and possibly time-consuming) operation.

  Which is to say, if this function fails, SDL_CopyFile() to a temporary file
  in the same directory as `newpath`, then SDL_RenamePath() from the
  temporary file to `newpath` and SDL_RemovePath() on `oldpath` might work
  for files. Renaming a non-empty directory across filesystems is
  dramatically more complex, however.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-36)

  Source: [SDL_filesystem.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-387) · [LMX adapter: fs.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3477) · [SDL_filesystem.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-410) · [LMX adapter: fs.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3477)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_303d15e92f2a2e0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenamePath](https://wiki.libsdl.org/SDL3/SDL_RenamePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3678)

  Rename a file or directory in a writable storage container.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3678):**

  ```lm2
  fs\sdl\RenameStoragePath(input_storage input_oldpath input_newpath)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **C implementation:** [SDL_storage.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-339)

  Source: [SDL_storage.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-581) · [LMX adapter: fs.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3659) · [SDL_storage.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-594) · [LMX adapter: fs.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3659)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d60c14348e5b3d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenameStoragePath](https://wiki.libsdl.org/SDL3/SDL_RenameStoragePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L758)

  Determine the encoding used internally by the FilePath functions Use apr_os_locale_encoding() and/or apr_os_default_encoding() to get the name of the path encoding if it's not UTF-8.

  **Call shape [`apr_filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L758):**

  ```lm2
  fs\apr\filepath_encoding(input_style input_p)
  ```

  **C implementation — source variants:** [unix/filepath.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-306) · [win32/filepath.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-993)

  Source: [apr_file_info.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-412) · [LMX adapter: fs.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-749) · [apr_file_info.h:419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-419) · [LMX adapter: fs.lm2:749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-749)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b1a5a55affbcff30).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L1003)

  Return the default file path (for relative file names)

  **Call shape [`apr_filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L1003):**

  ```lm2
  fs\apr\filepath_get(input_path input_flags input_p)
  ```

  **C implementation — source variants:** [netware/filesys.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilesys.c&lang=en#line-67) · [os2/filesys.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilesys.c&lang=en#line-109) · [filepath.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-37) · [win32/filesys.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilesys.c&lang=en#line-173)

  Source: [apr_file_info.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-386) · [LMX adapter: fs.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-993) · [apr_file_info.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-393) · [LMX adapter: fs.lm2:993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-993)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f433b74409a52857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L1040)

  Merge a list of search path components into a single search path emtpy strings in the source array are ignored. the path separator in `liststr` is system specific; e.g., ':' on Unix, ';' on Windows, etc.

  **Call shape [`apr_filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L1040):**

  ```lm2
  fs\apr\filepath_list_merge(input_liststr input_pathelts input_p)
  ```

  **C implementation — source variants:** [unix/filepath.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-299) · [win32/filepath.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-985)

  Source: [apr_file_info.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-373) · [LMX adapter: fs.lm2:1029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1029) · [apr_file_info.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-382) · [LMX adapter: fs.lm2:1029](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1029)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ffb64ba2016ab025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L789)

  Split a search path into separate components empty path components do not become part of `pathelts.` the path separator in `liststr` is system specific; e.g., ':' on Unix, ';' on Windows, etc.

  **Call shape [`apr_filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L789):**

  ```lm2
  fs\apr\filepath_list_split(input_pathelts input_liststr input_p)
  ```

  **C implementation — source variants:** [unix/filepath.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-292) · [win32/filepath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-978)

  Source: [apr_file_info.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-360) · [LMX adapter: fs.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-778) · [apr_file_info.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-369) · [LMX adapter: fs.lm2:778](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-778)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9095b6d45911e65b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L1024)

  Merge additional file path onto the previously processed rootpath if the flag APR_FILEPATH_TRUENAME is given, and the addpath contains wildcard characters ('*', '?') on platforms that don't support such characters within filenames, the paths will be merged, but the result code will be APR_EPATHWILD, and all further segments will not reflect the true filenames including the wildcard and following segments.

  **Call shape [`apr_filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L1024):**

  ```lm2
  fs\apr\filepath_merge(input_newpath input_rootpath input_addpath input_flags input_p)
  ```

  **C implementation — source variants:** [unix/filepath.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-81) · [win32/filepath.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-352)

  Source: [apr_file_info.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-341) · [LMX adapter: fs.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1008) · [apr_file_info.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-354) · [LMX adapter: fs.lm2:1008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1008)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d5706720145d03e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L369)

  Extract the rootpath from the given filepath on return, filepath points to the first non-root character in the given filepath. In the simplest example, given a filepath of "/foo", returns the rootpath of "/" and filepath points at "foo". This is far more complex on other platforms, which will canonicalize the root form to a consistant format, given the APR_FILEPATH_TRUENAME flag, and also test for the validity of that root (e.g., that a drive d:/ or network share //machine/foovol/).

  **Call shape [`apr_filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L369):**

  ```lm2
  fs\apr\filepath_root(input_rootpath input_filepath input_flags input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Extract the rootpath from the given filepath on return, filepath points to the first non-root character in the given filepath. In the simplest example, given a filepath of "/foo", returns the rootpath of "/" and filepath points at "foo". This is far more complex on other platforms, which will canonicalize the root form to a consistant format, given the APR_FILEPATH_TRUENAME flag, and also test for the validity of that root (e.g., that a drive d:/ or network share //machine/foovol/).

  The function returns APR_ERELATIVE if filepath isn't rooted (an error), APR_EINCOMPLETE if the root path is ambiguous (but potentially legitimate, e.g. "/" on Windows is incomplete because it doesn't specify the drive letter), or APR_EBADPATH if the root is simply invalid. APR_SUCCESS is returned if filepath is an absolute path.

  </details>

  **C implementation — source variants:** [unix/filepath.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-64) · [win32/filepath.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-40)

  Source: [apr_file_info.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-313) · [LMX adapter: fs.lm2:354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-354) · [apr_file_info.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-336) · [LMX adapter: fs.lm2:354](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-354)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fe4c4aa63578b8c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L421)

  Set the default file path (for relative file names)

  **Call shape [`apr_filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L421):**

  ```lm2
  fs\apr\filepath_set(input_path input_p)
  ```

  **C implementation — source variants:** [netware/filesys.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilesys.c&lang=en#line-98) · [os2/filesys.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilesys.c&lang=en#line-137) · [filepath.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-56) · [win32/filesys.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilesys.c&lang=en#line-206)

  Source: [apr_file_info.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-396) · [LMX adapter: fs.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-413) · [apr_file_info.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-401) · [LMX adapter: fs.lm2:413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-413)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1ec7bf2314b39b02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

<a id="purpose-directories"></a>
## Directories and traversal

Create a directory, open it for iteration or enumerate it through a callback. Read entry information before the next step when the chosen interface reuses its buffer.

| Arguments | Meaning and use |
| --- | --- |
| `lfs`, `dir`, `storage`, `dp`, `fs` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `dirname` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `pattern`, `callback`, `userdata`, `fno`, `count`, `perm`, `e`, `info` | An entry pattern, traversal callback and entry information. Wanted selects metadata fields; off is the directory position, and perm/mode sets new-directory permissions. |

- [`fs\CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3517)

  Create a directory, and any missing parent directories.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3517):**

  ```lm2
  fs\sdl\CreateDirectory(input_path)
  ```

  <a id="worked-capi_d6836e2b5b1f093f"></a>
  **LMX example · `SDL_CreateDirectory`**

  Record the answer from `CreateDirectory` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\CreateDirectory(path)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This reports success if `path` already exists as a directory.

  If parent directories are missing, it will also create them. Note that if
  this fails, it will not remove any parent directories it already made.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-58)

  Source: [SDL_filesystem.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-288) · [LMX adapter: fs.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3510) · [SDL_filesystem.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-304) · [LMX adapter: fs.lm2:3510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6836e2b5b1f093f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateDirectory](https://wiki.libsdl.org/SDL3/SDL_CreateDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3628)

  Create a directory in a writable storage container.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3628):**

  ```lm2
  fs\sdl\CreateStorageDirectory(input_storage input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **C implementation:** [SDL_storage.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-286)

  Source: [SDL_storage.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-524) · [LMX adapter: fs.lm2:3619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3619) · [SDL_storage.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-536) · [LMX adapter: fs.lm2:3619](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3619)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_211db76e32ca46d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_CreateStorageDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3551)

  Enumerate a directory through a callback function.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3551):**

  ```lm2
  fs\sdl\EnumerateDirectory(input_path input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function provides every directory entry through an app-provided
  callback, called once for each directory entry, until all results have been
  provided or the callback returns either SDL_ENUM_SUCCESS or
  SDL_ENUM_FAILURE.

  This will return false if there was a system problem in general, or if a
  callback returns SDL_ENUM_FAILURE. A successful return means a callback
  returned SDL_ENUM_SUCCESS to halt enumeration, or all directory entries
  were enumerated.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-119)

  Source: [SDL_filesystem.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-346) · [LMX adapter: fs.lm2:3540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3540) · [SDL_filesystem.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-369) · [LMX adapter: fs.lm2:3540](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3540)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_305bc1c363fa4943).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnumerateDirectory](https://wiki.libsdl.org/SDL3/SDL_EnumerateDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3654)

  Enumerate a directory in a storage container through a callback function.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3654):**

  ```lm2
  fs\sdl\EnumerateStorageDirectory(input_storage input_path input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function provides every directory entry through an app-provided
  callback, called once for each directory entry, until all results have been
  provided or the callback returns either SDL_ENUM_SUCCESS or
  SDL_ENUM_FAILURE.

  This will return false if there was a system problem in general, or if a
  callback returns SDL_ENUM_FAILURE. A successful return means a callback
  returned SDL_ENUM_SUCCESS to halt enumeration, or all directory entries
  were enumerated.

  If `path` is NULL, this is treated as a request to enumerate the root of
  the storage container's tree. An empty string also works for this.

  since: This function is available since SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **C implementation:** [SDL_storage.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-304)

  Source: [SDL_storage.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-538) · [LMX adapter: fs.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3641) · [SDL_storage.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-565) · [LMX adapter: fs.lm2:3641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3641)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_831715042406bdf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnumerateStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_EnumerateStorageDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3807)

  Get what the system believes is the "current working directory."

  **Result:** a UTF-8 string of the current working directory in
  platform-dependent notation. NULL if there's a problem. This
  should be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3807):**

  ```lm2
  fs\sdl\GetCurrentDirectory()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For systems without a concept of a current working directory, this will
  still attempt to provide something reasonable.

  SDL does not provide a means to _change_ the current working directory; for
  platforms without this concept, this would cause surprises with file access
  outside of SDL.

  The returned path is guaranteed to end with a path separator ('\\' on
  Windows, '/' on most other platforms).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-537)

  Source: [SDL_filesystem.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-508) · [LMX adapter: fs.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3799) · [SDL_filesystem.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-529) · [LMX adapter: fs.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3799)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6d6b69233691886).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentDirectory](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3583)

  Enumerate a directory tree, filtered by pattern, and return a list.

  **Result:** an array of strings on success or NULL on failure; call
  SDL_GetError() for more information. This is a single allocation
  that should be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3583):**

  ```lm2
  fs\sdl\GlobDirectory(input_path input_pattern input_flags input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Files are filtered out if they don't match the string in `pattern`, which
  may contain wildcard characters `*` (match everything) and `?` (match one
  character). If pattern is NULL, no filtering is done and all results are
  returned. Subdirectories are permitted, and are specified with a path
  separator of `/`. Wildcard characters `*` and `?` never match a path
  separator.

  `flags` may be set to SDL_GLOB_CASEINSENSITIVE to make the pattern matching
  case-insensitive.

  The returned array is always NULL-terminated, for your iterating
  convenience, but if `count` is non-NULL, on return it will contain the
  number of items in the array, not counting the NULL terminator.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-478)

  Source: [SDL_filesystem.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-475) · [LMX adapter: fs.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3570) · [SDL_filesystem.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-506) · [LMX adapter: fs.lm2:3570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3570)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a7cbea0d7456677).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GlobDirectory](https://wiki.libsdl.org/SDL3/SDL_GlobDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3699)

  Enumerate a directory tree, filtered by pattern, and return a list.

  **Result:** an array of strings on success or NULL on failure; call
  SDL_GetError() for more information. The caller should pass the
  returned pointer to SDL_free when done with it. This is a single
  allocation that should be freed with SDL_free() when it is no
  longer needed.

  **Call shape [`SDL_GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3699):**

  ```lm2
  fs\sdl\GlobStorageDirectory(input_storage input_path input_pattern input_flags input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Files are filtered out if they don't match the string in `pattern`, which
  may contain wildcard characters `*` (match everything) and `?` (match one
  character). If pattern is NULL, no filtering is done and all results are
  returned. Subdirectories are permitted, and are specified with a path
  separator of '/'. Wildcard characters `*` and `?` never match a path
  separator.

  `flags` may be set to SDL_GLOB_CASEINSENSITIVE to make the pattern matching
  case-insensitive.

  The returned array is always NULL-terminated, for your iterating
  convenience, but if `count` is non-NULL, on return it will contain the
  number of items in the array, not counting the NULL terminator.

  If `path` is NULL, this is treated as a request to enumerate the root of
  the storage container's tree. An empty string also works for this.

  threadsafety: It is safe to call this function from any thread, assuming
  the `storage` object is thread-safe.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_storage.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-434)

  Source: [SDL_storage.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-640) · [LMX adapter: fs.lm2:3683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3683) · [SDL_storage.h:678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-678) · [LMX adapter: fs.lm2:3683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3683)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ea66b209feff787).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GlobStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_GlobStorageDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L4060)

  Opens a file by given dir entry. Optimization purposes, when traversing a file system with SPIFFS_readdir a normal SPIFFS_open would need to traverse the filesystem again to find the file, whilst SPIFFS_open_by_dirent already knows where the file resides.

  **Call shape [`SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L4060):**

  ```lm2
  fs\spiffs\SPIFFS_open_by_dirent(input_fs input_e input_flags input_mode)
  ```

  **C implementation:** [spiffs_hydrogen.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-290)

  Source: [spiffs.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-422) · [LMX adapter: fs.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4044) · [spiffs.h:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-435) · [LMX adapter: fs.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4044)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_e73c615f884b2035).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:435 (spiffs: SPIFFS_open_by_dirent)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-435) · [LMX adapter: fs.lm2:4044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4044)

- [`fs\dir_close`](../../docs/core_catalog/bindings/fs.lm2#L1051)

  close the specified directory.

  **Call shape [`apr_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L1051):**

  ```lm2
  fs\apr\dir_close(input_thedir)
  ```

  **C implementation — source variants:** [os2/dir.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-54) · [unix/dir.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-109) · [win32/dir.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-106)

  Source: [apr_file_info.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-248) · [LMX adapter: fs.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1045) · [apr_file_info.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-252) · [LMX adapter: fs.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1045)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_520432253d0f410c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_make`](../../docs/core_catalog/bindings/fs.lm2#L280)

  Create a new directory on the file system.

  **Call shape [`apr_dir_make`](../../docs/core_catalog/bindings/fs.lm2#L280):**

  ```lm2
  fs\apr\dir_make(input_path input_perm input_pool)
  ```

  **C implementation — source variants:** [os2/dir.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-133) · [unix/dir.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-297) · [win32/dir.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-289)

  Source: [apr_file_io.h:895](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-895) · [LMX adapter: fs.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-270) · [apr_file_io.h:901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-901) · [LMX adapter: fs.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-270)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d0740ae945ca9a98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L289)

  Creates a new directory on the file system, but behaves like 'mkdir -p'. Creates intermediate directories as required. No error will be reported if PATH already exists.

  **Call shape [`apr_dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L289):**

  ```lm2
  fs\apr\dir_make_recursive(input_path input_perm input_pool)
  ```

  **C implementation — source variants:** [dir_make_recurse.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir_make_recurse.c&lang=en#line-63) · [unix/dir.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-310) · [win32/dir.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-342)

  Source: [apr_file_io.h:904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-904) · [LMX adapter: fs.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-270) · [apr_file_io.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-911) · [LMX adapter: fs.lm2:270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-270)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9f33f97e584c1b1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_open`](../../docs/core_catalog/bindings/fs.lm2#L804)

  Open the specified directory.

  **Call shape [`apr_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L804):**

  ```lm2
  fs\apr\dir_open(input_new_dir input_dirname input_pool)
  ```

  **C implementation — source variants:** [os2/dir.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-32) · [unix/dir.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-75) · [win32/dir.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-48)

  Source: [apr_file_info.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-238) · [LMX adapter: fs.lm2:794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-794) · [apr_file_info.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-244) · [LMX adapter: fs.lm2:794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-794)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_58d3f8992031c0ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_read`](../../docs/core_catalog/bindings/fs.lm2#L682)

  Read the next entry from the specified directory. No ordering is guaranteed for the entries read.

  **Call shape [`apr_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L682):**

  ```lm2
  fs\apr\dir_read(input_finfo input_wanted input_thedir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If `APR_INCOMPLETE` is returned all the fields in `finfo` may
  not be filled in, and you need to check the `finfo`->valid bitmask
  to verify that what you're looking for is there. When no more
  entries are available, APR_ENOENT is returned.

  </details>

  **C implementation — source variants:** [os2/dir.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-71) · [unix/dir.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-142) · [win32/dir.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-112)

  Source: [apr_file_info.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-254) · [LMX adapter: fs.lm2:672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-672) · [apr_file_info.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-267) · [LMX adapter: fs.lm2:672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-672)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4ed769e871310094).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L434)

  Remove directory from the file system. Removing a directory which is in-use (e.g., the current working directory, or during apr_dir_read, or with an open file) is not portable.

  **Call shape [`apr_dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L434):**

  ```lm2
  fs\apr\dir_remove(input_path input_pool)
  ```

  **C implementation — source variants:** [os2/dir.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-140) · [unix/dir.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-343) · [win32/dir.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-381)

  Source: [apr_file_io.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-915) · [LMX adapter: fs.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-425) · [apr_file_io.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-922) · [LMX adapter: fs.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_be557cc404fa2da8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L1057)

  Rewind the directory to the first entry.

  **Call shape [`apr_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L1057):**

  ```lm2
  fs\apr\dir_rewind(input_thedir)
  ```

  **C implementation — source variants:** [os2/dir.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-126) · [unix/dir.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-291) · [win32/dir.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-274)

  Source: [apr_file_info.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-270) · [LMX adapter: fs.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1045) · [apr_file_info.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-274) · [LMX adapter: fs.lm2:1045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1045)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8e52ae2a98e41d7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L395)

  Find an existing directory suitable as a temporary storage location.

  **Call shape [`apr_temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L395):**

  ```lm2
  fs\apr\temp_dir_get(input_temp_dir input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function uses an algorithm to search for a directory that an
  an application can use for temporary storage.

  </details>

  **C implementation:** [tempdir.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ftempdir.c&lang=en#line-40)

  Source: [apr_file_io.h:987](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-987) · [LMX adapter: fs.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-387) · [apr_file_io.h:996](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-996) · [LMX adapter: fs.lm2:387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-387)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2fc657f8e04622e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1962)

  Change current directory

  **Call shape [`f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1962):**

  ```lm2
  fs\fatfs\f_chdir(input_path)
  ```

  **C implementation:** [ff.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4362)

  Source: [ff.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-341) · [LMX adapter: fs.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1956) · [ff.c:4363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4363)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f577d9c0633b09c8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1968)

  Change current drive

  **Call shape [`f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1968):**

  ```lm2
  fs\fatfs\f_chdrive(input_path)
  ```

  **C implementation:** [ff.c:4340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4340)

  Source: [ff.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-342) · [LMX adapter: fs.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1956) · [ff.c:4341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4341)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_bd2f150a1217df5d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1626)

  Find first file

  **Call shape [`f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1626):**

  ```lm2
  fs\fatfs\f_findfirst(input_dp input_fno input_path input_pattern)
  ```

  **C implementation:** [ff.c:4880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4880)

  Source: [ff.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-333) · [LMX adapter: fs.lm2:1615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1615) · [ff.c:4881](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4881)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_8ec1ca3dd8b399b6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1603)

  Find next file

  **Call shape [`f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1603):**

  ```lm2
  fs\fatfs\f_findnext(input_dp input_fno)
  ```

  **C implementation:** [ff.c:4855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4855)

  Source: [ff.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-334) · [LMX adapter: fs.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1595) · [ff.c:4856](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4856)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_b63876a51434d249).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1974)

  Create a sub directory

  **Call shape [`f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1974):**

  ```lm2
  fs\fatfs\f_mkdir(input_path)
  ```

  **C implementation:** [ff.c:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5181)

  Source: [ff.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-335) · [LMX adapter: fs.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1956) · [ff.c:5182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5182)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_749028598b9b9a9c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2843)

  Close a directory

  **Call shape [`lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2843):**

  ```lm2
  fs\littlefs\lfs_dir_close(input_lfs input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Releases any allocated resources.
  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6365)

  Source: [lfs.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-676) · [LMX adapter: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835) · [lfs.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-680) · [LMX adapter: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_888448bad9b79919).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:680 (littlefs: lfs_dir_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-680) · [LMX adapter: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835)

- [`fs\lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L2877)

  Open a directory

  **Call shape [`lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L2877):**

  ```lm2
  fs\littlefs\lfs_dir_open(input_lfs input_dir input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Once open a directory can be used with read to iterate over files.
  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6350)

  Source: [lfs.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-670) · [LMX adapter: fs.lm2:2867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2867) · [lfs.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-674) · [LMX adapter: fs.lm2:2867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2867)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d228af52ecc9100b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:674 (littlefs: lfs_dir_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-674) · [LMX adapter: fs.lm2:2867](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2867)

- [`fs\lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2907)

  Read an entry in the directory

  **Call shape [`lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2907):**

  ```lm2
  fs\littlefs\lfs_dir_read(input_lfs input_dir input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Fills out the info structure, based on the specified file or directory.
  Returns a positive value on success, 0 at the end of directory,
  or a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6379)

  Source: [lfs.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-682) · [LMX adapter: fs.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2897) · [lfs.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-687) · [LMX adapter: fs.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2897)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_45e9f601871c8e69).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:687 (littlefs: lfs_dir_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-687) · [LMX adapter: fs.lm2:2897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2897)

- [`fs\lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2850)

  Change the position of the directory to the beginning of the directory

  **Call shape [`lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2850):**

  ```lm2
  fs\littlefs\lfs_dir_rewind(input_lfs input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6423)

  Source: [lfs.h:705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-705) · [LMX adapter: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835) · [lfs.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-708) · [LMX adapter: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_6ee038a45fe40691).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:708 (littlefs: lfs_dir_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-708) · [LMX adapter: fs.lm2:2835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2835)

- [`fs\lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2892)

  Change the position of the directory

  **Call shape [`lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2892):**

  ```lm2
  fs\littlefs\lfs_dir_seek(input_lfs input_dir input_off)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The new off must be a value previous returned from tell and specifies
  an absolute offset in the directory seek.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6394)

  Source: [lfs.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-689) · [LMX adapter: fs.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2882) · [lfs.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-695) · [LMX adapter: fs.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2882)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_83d833cf91e17ead).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:695 (littlefs: lfs_dir_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-695) · [LMX adapter: fs.lm2:2882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2882)

- [`fs\lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2862)

  Return the position of the directory

  **Call shape [`lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2862):**

  ```lm2
  fs\littlefs\lfs_dir_tell(input_lfs input_dir)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The returned offset is only meant to be consumed by seek and may not make
  sense, but does indicate the current position in the directory iteration.

  Returns the position of the directory, or a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6409)

  Source: [lfs.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-697) · [LMX adapter: fs.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2854) · [lfs.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-703) · [LMX adapter: fs.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2854)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_da313469df66e007).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:703 (littlefs: lfs_dir_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-703) · [LMX adapter: fs.lm2:2854](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2854)

- [`fs\lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L2678)

  Create a directory

  **Call shape [`lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L2678):**

  ```lm2
  fs\littlefs\lfs_mkdir(input_lfs input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6335)

  Source: [lfs.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-664) · [LMX adapter: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670) · [lfs.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-667) · [LMX adapter: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_6236ae4923d8b151).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:667 (littlefs: lfs_mkdir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-667) · [LMX adapter: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670)

<a id="purpose-handles"></a>
## Opening and closing

Opening associates a path and access mode with a handle. Files, directories and storage objects have different types and close operations; finish dependent reads and writes before closing.

### Standard I/O streams and pipes

| Arguments | Meaning and use |
| --- | --- |
| `thefile` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `filename` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `pool`, `in`, `out`, `flags`, `blocking`, `std`, `pool_in`, `pool_out` | Pipe ends, blocking mode and the selected standard stream. Memory pools control APR handle lifetime. |

- [`fs\file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L266)

  Create a named pipe.

  **Call shape [`apr_file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L266):**

  ```lm2
  fs\apr\file_namedpipe_create(input_filename input_perm input_pool)
  ```

  **C implementation — source variants:** [netware/pipe.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-232) · [os2/pipe.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-166) · [unix/pipe.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-280) · [win32/pipe.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-228)

  Source: [apr_file_io.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-760) · [LMX adapter: fs.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-256) · [apr_file_io.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-766) · [LMX adapter: fs.lm2:256](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-256)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62db23e9835d74ca).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L820)

  open standard error as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Call shape [`apr_file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L820):**

  ```lm2
  fs\apr\file_open_flags_stderr(input_thefile input_flags input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  flags should be used. The #APR_FOPEN_WRITE flag will
  be set unconditionally.
  See remarks for apr_file_open_stderr().

  </details>

  **C implementation — source variants:** [os2/open.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-225) · [unix/open.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-333) · [win32/open.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-679)

  Source: [apr_file_io.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-373) · [LMX adapter: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-809) · [apr_file_io.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-390) · [LMX adapter: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-809)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_60246772f8fee89f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L829)

  open standard input as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Call shape [`apr_file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L829):**

  ```lm2
  fs\apr\file_open_flags_stdin(input_thefile input_flags input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  flags should be used. The #APR_FOPEN_WRITE flag will
  be set unconditionally.
  See remarks for apr_file_open_stderr().

  </details>

  **C implementation — source variants:** [os2/open.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-245) · [unix/open.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-351) · [win32/open.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-717)

  Source: [apr_file_io.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-415) · [LMX adapter: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-809) · [apr_file_io.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-432) · [LMX adapter: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-809)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5e9c73078a15e3a1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L838)

  open standard output as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Call shape [`apr_file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L838):**

  ```lm2
  fs\apr\file_open_flags_stdout(input_thefile input_flags input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  flags should be used. The #APR_FOPEN_WRITE flag will
  be set unconditionally.
  See remarks for apr_file_open_stderr().

  </details>

  **C implementation — source variants:** [os2/open.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-235) · [unix/open.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-342) · [win32/open.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-698)

  Source: [apr_file_io.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-394) · [LMX adapter: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-809) · [apr_file_io.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-411) · [LMX adapter: fs.lm2:809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-809)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4690aacf9a0e88a0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L900)

  Open standard error as an apr file pointer. The only reason that the apr_file_open_std* functions exist is that you may not always have a stderr/out/in on Windows. This is generally a problem with newer versions of Windows and services.

  **Call shape [`apr_file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L900):**

  ```lm2
  fs\apr\file_open_stderr(input_thefile input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The other problem is that the C library functions generally work
  differently on Windows and Unix.  So, by using apr_file_open_std*
  functions, you can get a handle to an APR struct that works with
  the APR functions which are supposed to work identically on all
  platforms.

  </details>

  **C implementation — source variants:** [os2/open.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-255) · [unix/open.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-360) · [win32/open.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-736)

  Source: [apr_file_io.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-335) · [LMX adapter: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-890) · [apr_file_io.h:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-350) · [LMX adapter: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-890)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_31b5660a33f5ad6b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L907)

  open standard input as an apr file pointer. See remarks for apr_file_open_stderr().

  **Call shape [`apr_file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L907):**

  ```lm2
  fs\apr\file_open_stdin(input_thefile input_pool)
  ```

  **C implementation — source variants:** [os2/open.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-267) · [unix/open.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-372) · [win32/open.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-746)

  Source: [apr_file_io.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-363) · [LMX adapter: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-890) · [apr_file_io.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-370) · [LMX adapter: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-890)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9ad779bc6b9d0370).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L914)

  open standard output as an apr file pointer. See remarks for apr_file_open_stderr().

  **Call shape [`apr_file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L914):**

  ```lm2
  fs\apr\file_open_stdout(input_thefile input_pool)
  ```

  **C implementation — source variants:** [os2/open.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-261) · [unix/open.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-366) · [win32/open.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-741)

  Source: [apr_file_io.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-353) · [LMX adapter: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-890) · [apr_file_io.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-360) · [LMX adapter: fs.lm2:890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-890)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fb0dab6eaaeb4e6c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L988)

  Create an anonymous pipe. By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app.

  **Call shape [`apr_file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L988):**

  ```lm2
  fs\apr\file_pipe_create(input_in input_out input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  deprecated: @see apr_file_pipe_create_pools()

  </details>

  **C implementation — source variants:** [netware/pipe.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-197) · [os2/pipe.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-127) · [unix/pipe.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-244) · [win32/pipe.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-66)

  Source: [apr_file_io.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-691) · [LMX adapter: fs.lm2:976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-976) · [apr_file_io.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-704) · [LMX adapter: fs.lm2:976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-976)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7a96ecbcbc374075).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L951)

  Create an anonymous pipe which portably supports async timeout options. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK By default, the returned file descriptors will be inherited by child processes created using apr_proc_create().

  **Call shape [`apr_file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L951):**

  ```lm2
  fs\apr\file_pipe_create_ex(input_in input_out input_blocking input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an anonymous pipe which portably supports async timeout options. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app. Use this function rather than apr_file_pipe_create() to create pipes where one or both ends require non-blocking semantics.

  deprecated: @see apr_file_pipe_create_pools()

  </details>

  **C implementation — source variants:** [netware/pipe.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-202) · [os2/pipe.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-134) · [unix/pipe.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-250) · [win32/pipe.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-74)

  Source: [apr_file_io.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-708) · [LMX adapter: fs.lm2:937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-937) · [apr_file_io.h:728](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-728) · [LMX adapter: fs.lm2:937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-937)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cc8a7d22733b4991).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L971)

  Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK By default, the returned file descriptors will be inherited by child processes created using apr_proc_create().

  **Call shape [`apr_file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L971):**

  ```lm2
  fs\apr\file_pipe_create_pools(input_in input_out input_blocking input_pool_in input_pool_out)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app. Use this function rather than apr_file_pipe_create() to create pipes where one or both ends require non-blocking semantics.

  </details>

  **C implementation — source variants:** [netware/pipe.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-218) · [os2/pipe.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-149) · [unix/pipe.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-266) · [win32/pipe.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-82)

  Source: [apr_file_io.h:733](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-733) · [LMX adapter: fs.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-956) · [apr_file_io.h:754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-754) · [LMX adapter: fs.lm2:956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-956)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0901a5455c854fd6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2219)

  **Call shape [`gb_file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2219):**

  ```lm2
  fs\gb\file_get_standard(input_std)
  ```

  <a id="worked-capi_a8680cfcf445858e"></a>
  **LMX example · `gb_file_get_standard`**

  Collect the inputs of `file_get_standard` in one method description.

  ```lm2
  ReadFileGetStandard:
      fs\gb\gbFileStandardType: std
      return: const: @fs\gb\gbFile
      run:
          return: fs\gb\file_get_standard(std)
  ```

  Calling `run` yields a `gbFile_ptr_const` value that another method of the same input type can receive.

  **Implementation in header — source variants:** [gb.h:7823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7823) · [LMX adapter: fs.lm2:2214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2214) · [gb.h:7873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7873) · [LMX adapter: fs.lm2:2214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2214)

  Source: [gb.h:2020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2020) · [LMX adapter: fs.lm2:2214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2214)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a8680cfcf445858e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2020 (gb: gb_file_get_standard)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2020) · [LMX adapter: fs.lm2:2214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2214)

### Storage objects and system directories

| Arguments | Meaning and use |
| --- | --- |
| `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `props`, `iface`, `userdata`, `override`, `org`, `app`, `folder` | SDL storage settings, interface implementation and its userdata. Org/app selects application storage; folder selects a system directory. |

- [`fs\CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3832)

  Closes and frees a storage container.

  **Result:** true if the container was freed with no errors, false otherwise;
  call SDL_GetError() for more information. Even if the function
  returns an error, the container data will be freed; the error is
  only for informational purposes.

  **Call shape [`SDL_CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3832):**

  ```lm2
  fs\sdl\CloseStorage(input_storage)
  ```

  <a id="worked-capi_f851946feb817339"></a>
  **LMX example · `SDL_CloseStorage`**

  Record the answer from `CloseStorage` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\CloseStorage(storage)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenFileStorage
  sa: SDL_OpenStorage
  sa: SDL_OpenTitleStorage
  sa: SDL_OpenUserStorage

  </details>

  **C implementation:** [SDL_storage.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-204)

  Source: [SDL_storage.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-434) · [LMX adapter: fs.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3823) · [SDL_storage.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-450) · [LMX adapter: fs.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f851946feb817339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseStorage](https://wiki.libsdl.org/SDL3/SDL_CloseStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3400)

  Finds the most suitable user folder for a specific purpose.

  **Result:** either a null-terminated C string containing the full path to the
  folder, or NULL if an error happened.

  **Call shape [`SDL_GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3400):**

  ```lm2
  fs\sdl\GetUserFolder(input_folder)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Many OSes provide certain standard folders for certain purposes, such as
  storing pictures, music or videos for a certain user. This function gives
  the path for many of those special locations.

  This function is specifically for _user_ folders, which are meant for the
  user to access and manage. For application-specific folders, meant to hold
  data for the application to manage, see SDL_GetBasePath() and
  SDL_GetPrefPath().

  The returned path is guaranteed to end with a path separator ('\\' on
  Windows, '/' on most other platforms).

  If NULL is returned, the error may be obtained with SDL_GetError().

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-498)

  Source: [SDL_filesystem.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-211) · [LMX adapter: fs.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3393) · [SDL_filesystem.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-236) · [LMX adapter: fs.lm2:3393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3393)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ccbd93bc0c53f339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetUserFolder](https://wiki.libsdl.org/SDL3/SDL_GetUserFolder) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3535)

  Opens up a container for local filesystem storage.

  **Result:** a filesystem storage container on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3535):**

  ```lm2
  fs\sdl\OpenFileStorage(input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is provided for development and tools. Portable applications should
  use SDL_OpenTitleStorage() for access to game data and
  SDL_OpenUserStorage() for access to user data.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseStorage
  sa: SDL_GetStorageFileSize
  sa: SDL_GetStorageSpaceRemaining
  sa: SDL_OpenTitleStorage
  sa: SDL_OpenUserStorage
  sa: SDL_ReadStorageFile
  sa: SDL_WriteStorageFile

  </details>

  **C implementation:** [SDL_storage.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-177)

  Source: [SDL_storage.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-381) · [LMX adapter: fs.lm2:3528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3528) · [SDL_storage.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-403) · [LMX adapter: fs.lm2:3528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3528)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56af0fa2cf883a5a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenFileStorage](https://wiki.libsdl.org/SDL3/SDL_OpenFileStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3784)

  Opens up a container using a client-provided storage interface.

  **Result:** a storage container on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3784):**

  ```lm2
  fs\sdl\OpenStorage(input_iface input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Applications do not need to use this function unless they are providing
  their own SDL_Storage implementation. If you just need an SDL_Storage, you
  should use the built-in implementations in SDL, like SDL_OpenTitleStorage()
  or SDL_OpenUserStorage().

  This function makes a copy of `iface` and the caller does not need to keep
  it around after this call.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseStorage
  sa: SDL_GetStorageFileSize
  sa: SDL_GetStorageSpaceRemaining
  sa: SDL_INIT_INTERFACE
  sa: SDL_ReadStorageFile
  sa: SDL_StorageReady
  sa: SDL_WriteStorageFile

  </details>

  **C implementation:** [SDL_storage.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-182)

  Source: [SDL_storage.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-405) · [LMX adapter: fs.lm2:3774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3774) · [SDL_storage.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-432) · [LMX adapter: fs.lm2:3774](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3774)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da91d02b23e15b1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenStorage](https://wiki.libsdl.org/SDL3/SDL_OpenStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3565)

  Opens up a read-only container for the application's filesystem.

  **Result:** a title storage container on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3565):**

  ```lm2
  fs\sdl\OpenTitleStorage(input_override input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  By default, SDL_OpenTitleStorage uses the generic storage implementation.
  When the path override is not provided, the generic implementation will use
  the output of SDL_GetBasePath as the base path.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseStorage
  sa: SDL_GetStorageFileSize
  sa: SDL_OpenUserStorage
  sa: SDL_ReadStorageFile

  </details>

  **C implementation:** [SDL_storage.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-89)

  Source: [SDL_storage.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-334) · [LMX adapter: fs.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3556) · [SDL_storage.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-353) · [LMX adapter: fs.lm2:3556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3556)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_141aba106bb0a091).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenTitleStorage](https://wiki.libsdl.org/SDL3/SDL_OpenTitleStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3598)

  Opens up a container for a user's unique read/write filesystem.

  **Result:** a user storage container on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3598):**

  ```lm2
  fs\sdl\OpenUserStorage(input_org input_app input_props)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  While title storage can generally be kept open throughout runtime, user
  storage should only be opened when the client is ready to read/write files.
  This allows the backend to properly batch file operations and flush them
  when the container has been closed; ensuring safe and optimal save I/O.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseStorage
  sa: SDL_GetStorageFileSize
  sa: SDL_GetStorageSpaceRemaining
  sa: SDL_OpenTitleStorage
  sa: SDL_ReadStorageFile
  sa: SDL_StorageReady
  sa: SDL_WriteStorageFile

  </details>

  **C implementation:** [SDL_storage.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-133)

  Source: [SDL_storage.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-355) · [LMX adapter: fs.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3588) · [SDL_storage.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-379) · [LMX adapter: fs.lm2:3588](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3588)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c73bd0d00f7320bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenUserStorage](https://wiki.libsdl.org/SDL3/SDL_OpenUserStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Opening, creating, closing and duplicating handles

| Arguments | Meaning and use |
| --- | --- |
| `file`, `fs`, `lfs`, `fp`, `dp`, `fh` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filename`, `fname`, `name` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `mode`, `flags`, `new_file`, `old_file`, `flag`, `perm`, `newf`, `templ` | Open mode/permissions, source/new handles for duplication, a temporary-name template and file-buffer configuration. |

- [`fs\SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4090)

  Closes a filehandle. If there are pending write operations, these are finalized before closing.

  **Call shape [`SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4090):**

  ```lm2
  fs\spiffs\SPIFFS_close(input_fs input_fh)
  ```

  **C implementation:** [spiffs_hydrogen.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-894)

  Source: [spiffs.h:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-531) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082) · [spiffs.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-536) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_173f1b6ea97c8787).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:536 (spiffs: SPIFFS_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-536) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

- [`fs\SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4446)

  Closes a directory stream

  **Call shape [`SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4446):**

  ```lm2
  fs\spiffs\SPIFFS_closedir(input_d)
  ```

  **C implementation:** [spiffs_hydrogen.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1140)

  Source: [spiffs.h:587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-587) · [LMX adapter: fs.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4440) · [spiffs.h:591](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-591) · [LMX adapter: fs.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4440)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_d1d0605692f34462).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:591 (spiffs: SPIFFS_closedir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-591) · [LMX adapter: fs.lm2:4440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4440)

- [`fs\SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L4012)

  Creates a new file.

  **Call shape [`SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L4012):**

  ```lm2
  fs\spiffs\SPIFFS_creat(input_fs input_path input_mode)
  ```

  **C implementation:** [spiffs_hydrogen.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-184)

  Source: [spiffs.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-403) · [LMX adapter: fs.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4002) · [spiffs.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-409) · [LMX adapter: fs.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4002)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_3b805087fd28709b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:409 (spiffs: SPIFFS_creat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-409) · [LMX adapter: fs.lm2:4002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4002)

- [`fs\SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L3997)

  Opens/creates a file.

  **Call shape [`SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L3997):**

  ```lm2
  fs\spiffs\SPIFFS_open(input_fs input_path input_flags input_mode)
  ```

  **C implementation:** [spiffs_hydrogen.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-209)

  Source: [spiffs.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-411) · [LMX adapter: fs.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3984) · [spiffs.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-420) · [LMX adapter: fs.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3984)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_7828c9983e54fee1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:420 (spiffs: SPIFFS_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-420) · [LMX adapter: fs.lm2:3984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3984)

- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4297)

  Opens a file by given page index. Optimization purposes, opens a file by directly pointing to the page index in the spi flash. If the page index does not point to a file header SPIFFS_ERR_NOT_A_FILE is returned.

  **Call shape [`SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4297):**

  ```lm2
  fs\spiffs\SPIFFS_open_by_page(input_fs input_page_ix input_flags input_mode)
  ```

  **C implementation:** [spiffs_hydrogen.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-323)

  Source: [spiffs.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-437) · [LMX adapter: fs.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4282) · [spiffs.h:451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-451) · [LMX adapter: fs.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4282)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_6b5a3d4c7e487728).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:451 (spiffs: SPIFFS_open_by_page)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-451) · [LMX adapter: fs.lm2:4282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4282)

- [`fs\SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L3964)

  Opens a directory stream corresponding to the given name. The stream is positioned at the first entry in the directory. On hydrogen builds the name argument is ignored as hydrogen builds always correspond to a flat file structure - no directories.

  **Call shape [`SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L3964):**

  ```lm2
  fs\spiffs\SPIFFS_opendir(input_fs input_name input_d)
  ```

  **C implementation:** [spiffs_hydrogen.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1045)

  Source: [spiffs.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-576) · [LMX adapter: fs.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3952) · [spiffs.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-585) · [LMX adapter: fs.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3952)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9455808d5c3552c4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:585 (spiffs: SPIFFS_opendir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-585) · [LMX adapter: fs.lm2:3952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3952)

- [`fs\file_close`](../../docs/core_catalog/bindings/fs.lm2#L1080)

  Close the specified file.

  **Call shape [`apr_file_close`](../../docs/core_catalog/bindings/fs.lm2#L1080):**

  ```lm2
  fs\apr\file_close(input_file)
  ```

  **C implementation — source variants:** [os2/open.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-122) · [unix/open.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-253) · [win32/open.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-493)

  Source: [apr_file_io.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-254) · [LMX adapter: fs.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1074) · [apr_file_io.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-258) · [LMX adapter: fs.lm2:1074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1074)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4fc11637ae78cc36).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_dup`](../../docs/core_catalog/bindings/fs.lm2#L875)

  Duplicate the specified file descriptor. *new_file must point to a valid apr_file_t, or point to NULL.

  **Call shape [`apr_file_dup`](../../docs/core_catalog/bindings/fs.lm2#L875):**

  ```lm2
  fs\apr\file_dup(input_new_file input_old_file input_p)
  ```

  **C implementation — source variants:** [os2/filedup.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=en#line-66) · [unix/filedup.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=en#line-128) · [win32/filedup.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=en#line-26)

  Source: [apr_file_io.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-617) · [LMX adapter: fs.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-865) · [apr_file_io.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-624) · [LMX adapter: fs.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c0b7800318bdd098).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L607)

  Duplicate the specified file descriptor and close the original new_file MUST point at a valid apr_file_t. It cannot be NULL.

  **Call shape [`apr_file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L607):**

  ```lm2
  fs\apr\file_dup2(input_new_file input_old_file input_p)
  ```

  **C implementation — source variants:** [os2/filedup.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=en#line-78) · [unix/filedup.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=en#line-134) · [win32/filedup.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=en#line-69)

  Source: [apr_file_io.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-628) · [LMX adapter: fs.lm2:597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-597) · [apr_file_io.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-636) · [LMX adapter: fs.lm2:597](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-597)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec633c45883679ca).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L932)

  Open a temporary file

  **Call shape [`apr_file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L932):**

  ```lm2
  fs\apr\file_mktemp(input_fp input_templ input_flags input_p)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function  generates  a unique temporary file name from template.
  The last six characters of template must be XXXXXX and these are replaced
  with a string that makes the filename unique. Since it will  be  modified,
  template must not be a string constant, but should be declared as a character
  array.

  </details>

  **C implementation — source variants:** [netware/mktemp.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fmktemp.c&lang=en#line-26) · [unix/mktemp.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fmktemp.c&lang=en#line-176)

  Source: [apr_file_io.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-966) · [LMX adapter: fs.lm2:919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-919) · [apr_file_io.h:983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-983) · [LMX adapter: fs.lm2:919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-919)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d52131b97f4ac852).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open`](../../docs/core_catalog/bindings/fs.lm2#L860)

  Open the specified file. #APR_FOPEN_READ open for reading #APR_FOPEN_WRITE open for writing #APR_FOPEN_CREATE create the file if not there #APR_FOPEN_APPEND file ptr is set to end prior to all writes #APR_FOPEN_TRUNCATE set length to zero if file exists #APR_FOPEN_BINARY not a text file #APR_FOPEN_BUFFERED buffer the data.

  **Call shape [`apr_file_open`](../../docs/core_catalog/bindings/fs.lm2#L860):**

  ```lm2
  fs\apr\file_open(input_newf input_fname input_flag input_perm input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Open the specified file. #APR_FOPEN_READ open for reading #APR_FOPEN_WRITE open for writing #APR_FOPEN_CREATE create the file if not there #APR_FOPEN_APPEND file ptr is set to end prior to all writes #APR_FOPEN_TRUNCATE set length to zero if file exists #APR_FOPEN_BINARY not a text file #APR_FOPEN_BUFFERED buffer the data.

  Default is non-buffered #APR_FOPEN_EXCL return error if #APR_FOPEN_CREATE and file exists #APR_FOPEN_DELONCLOSE delete the file after closing #APR_FOPEN_XTHREAD Platform dependent tag to open the file for use across multiple threads #APR_FOPEN_SHARELOCK Platform dependent support for higher level locked read/write access to support writes across process/machines #APR_FOPEN_NOCLEANUP Do not register a cleanup with the pool passed in on the `pool` argument (see below) #APR_FOPEN_SENDFILE_ENABLED Open with appropriate platform semantics for sendfile operations.

  Advisory only, apr_socket_sendfile does not check this flag #APR_FOPEN_LARGEFILE Platform dependent flag to enable large file support, see WARNING below #APR_FOPEN_SPARSE Platform dependent flag to enable sparse file support, see WARNING below #APR_FOPEN_NONBLOCK Platform dependent flag to enable non blocking file io If perm is #APR_FPROT_OS_DEFAULT and the file is being created, appropriate default permissions will be used. By default, the returned file descriptor will not be inherited by child processes created by apr_proc_create(). This can be changed using apr_file_inherit_set().

  </details>

  **C implementation — source variants:** [os2/open.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-33) · [unix/open.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-90) · [win32/open.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-321)

  Source: [apr_file_io.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-212) · [LMX adapter: fs.lm2:843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-843) · [apr_file_io.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-250) · [LMX adapter: fs.lm2:843](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d1827ef6050e00ff).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_close`](../../docs/core_catalog/bindings/fs.lm2#L1918)

  Close an open file object

  **Call shape [`f_close`](../../docs/core_catalog/bindings/fs.lm2#L1918):**

  ```lm2
  fs\fatfs\f_close(input_fp)
  ```

  <a id="worked-capi_40d9de916f340e83"></a>
  **LMX example · `f_close`**

  Collect the inputs of `f_close` in one method description.

  ```lm2
  ReadFClose:
      @fs\fatfs\FIL: fp
      return: fs\fatfs\FRESULT
      run:
          return: fs\fatfs\f_close(fp)
  ```

  Calling `run` yields a `FRESULT` value that another method of the same input type can receive.

  **C implementation:** [ff.c:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4304)

  Source: [ff.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-324) · [LMX adapter: fs.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1912) · [ff.c:4305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4305)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_40d9de916f340e83).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1907)

  Close an open directory

  **Call shape [`f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1907):**

  ```lm2
  fs\fatfs\f_closedir(input_dp)
  ```

  **C implementation:** [ff.c:4786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4786)

  Source: [ff.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-331) · [LMX adapter: fs.lm2:1901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1901) · [ff.c:4787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4787)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_1ba4f53c16859693).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_open`](../../docs/core_catalog/bindings/fs.lm2#L1748)

  Open or create a file

  **Call shape [`f_open`](../../docs/core_catalog/bindings/fs.lm2#L1748):**

  ```lm2
  fs\fatfs\f_open(input_fp input_path input_mode)
  ```

  **C implementation:** [ff.c:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3804)

  Source: [ff.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-323) · [LMX adapter: fs.lm2:1738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1738) · [ff.c:3805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3805)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_9e5d0e73fde725df).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1639)

  Open a directory

  **Call shape [`f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1639):**

  ```lm2
  fs\fatfs\f_opendir(input_dp input_path)
  ```

  **C implementation:** [ff.c:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4724)

  Source: [ff.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-330) · [LMX adapter: fs.lm2:1631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1631) · [ff.c:4725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4725)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_8f202c6ecdab47c7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_close`](../../docs/core_catalog/bindings/fs.lm2#L2488)

  **Call shape [`gb_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2488):**

  ```lm2
  fs\gb\file_close(input_file)
  ```

  **Implementation in header:** [gb.h:7714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7714) · [LMX adapter: fs.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2483)

  Source: [gb.h:2034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2034) · [LMX adapter: fs.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2483)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a8d2ef6134158117).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2034 (gb: gb_file_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2034) · [LMX adapter: fs.lm2:2483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2483)

- [`fs\file_create`](../../docs/core_catalog/bindings/fs.lm2#L2294)

  **Call shape [`gb_file_create`](../../docs/core_catalog/bindings/fs.lm2#L2294):**

  ```lm2
  fs\gb\file_create(input_file input_filename)
  ```

  **Implementation in header:** [gb.h:7794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7794) · [LMX adapter: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

  Source: [gb.h:2022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2022) · [LMX adapter: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_03e369028914cfcf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2022 (gb: gb_file_create)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2022) · [LMX adapter: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

- [`fs\gb\file_open`](../../docs/core_catalog/bindings/fs.lm2#L2300)

  **Call shape [`gb_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2300):**

  ```lm2
  fs\gb\file_open(input_file input_filename)
  ```

  **Implementation in header:** [gb.h:7799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7799) · [LMX adapter: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

  Source: [gb.h:2023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2023) · [LMX adapter: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_02cce8b6e229675f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2023 (gb: gb_file_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2023) · [LMX adapter: fs.lm2:2287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2287)

- [`fs\file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2378)

  **Call shape [`gb_file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2378):**

  ```lm2
  fs\gb\file_open_mode(input_file input_mode input_filename)
  ```

  **Implementation in header:** [gb.h:7701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7701) · [LMX adapter: fs.lm2:2369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2369)

  Source: [gb.h:2024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2024) · [LMX adapter: fs.lm2:2369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2369)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b59661983b80b74f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2024 (gb: gb_file_open_mode)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2024) · [LMX adapter: fs.lm2:2369](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2369)

- [`fs\lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2920)

  Close a file

  **Call shape [`lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2920):**

  ```lm2
  fs\littlefs\lfs_file_close(input_lfs input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any pending writes are written out to storage as though
  sync had been called and releases any allocated resources.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6187)

  Source: [lfs.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-596) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912) · [lfs.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-602) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_fac298f7bfa02e40).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:602 (littlefs: lfs_file_close)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-602) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

- [`fs\lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2970)

  Open a file

  **Call shape [`lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2970):**

  ```lm2
  fs\littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The mode that the file is opened in is determined by the flags, which
  are values from the enum lfs_open_flags that are bitwise-ored together.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6150)

  Source: [lfs.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-569) · [LMX adapter: fs.lm2:2958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2958) · [lfs.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-575) · [LMX adapter: fs.lm2:2958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2958)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_690940a9fd865800).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:575 (littlefs: lfs_file_open)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-575) · [LMX adapter: fs.lm2:2958](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2958)

- [`fs\lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2990)

  Open a file with extra configuration

  **Call shape [`lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2990):**

  ```lm2
  fs\littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The mode that the file is opened in is determined by the flags, which
  are values from the enum lfs_open_flags that are bitwise-ored together.

  The config struct provides additional config options per file as described
  above. The config struct must remain allocated while the file is open, and
  the config struct must be zeroed for defaults and backwards compatibility.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6167)

  Source: [lfs.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-582) · [LMX adapter: fs.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2975) · [lfs.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-592) · [LMX adapter: fs.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2975)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_6e8b268b535e49a0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:592 (littlefs: lfs_file_opencfg)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-592) · [LMX adapter: fs.lm2:2975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2975)

### Buffers, properties and supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `file`, `thefile`, `fs`, `fp`, `fd` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `fname`, `filename`, `from_path`, `to_path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `data`, `key`, `perms`, `buffer`, `bufsize`, `cleanup`, `attributes`, `attr_mask` | File buffering/user data, cleanup/event callback, permissions and an attribute-change mask. Offset/bytes specifies a position change. |

- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4144)

  Registers a callback function that keeps track on operations on file headers. Do note, that this callback is called from within internal spiffs mechanisms. Any operations on the actual file system being callbacked from in this callback will mess things up for sure - do not do this. This can be used to track where files are and move around during garbage collection, which in turn can be used to build location tables in ram. Used in conjuction with SPIFFS_open_by_page this may improve performance when opening a lot of files. Must be invoked after mount.

  **Call shape [`SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4144):**

  ```lm2
  fs\spiffs\SPIFFS_set_file_callback_func(input_fs input_cb_func)
  ```

  **C implementation:** [spiffs_hydrogen.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1286)

  Source: [spiffs.h:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-700) · [LMX adapter: fs.lm2:4133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4133) · [spiffs.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-714) · [LMX adapter: fs.lm2:4133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4133)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_f1174040a3d05cbb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:714 (spiffs: SPIFFS_set_file_callback_func)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-714) · [LMX adapter: fs.lm2:4133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4133)

- [`fs\file_append`](../../docs/core_catalog/bindings/fs.lm2#L324)

  Append the specified file to another file. The new file does not need to exist, it will be created if required. Note that advanced filesystem permissions such as ACLs are not duplicated by this API. The target permissions (including duplicating the source file permissions) are assigned only when the target file does not yet exist.

  **Call shape [`apr_file_append`](../../docs/core_catalog/bindings/fs.lm2#L324):**

  ```lm2
  fs\apr\file_append(input_from_path input_to_path input_perms input_pool)
  ```

  **C implementation:** [copy.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fcopy.c&lang=en#line-110)

  Source: [apr_file_io.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-308) · [LMX adapter: fs.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-309) · [apr_file_io.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-323) · [LMX adapter: fs.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_81ded4b79e7ab9c0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L238)

  Set attributes of the specified file. #APR_FILE_ATTR_READONLY - make the file readonly #APR_FILE_ATTR_EXECUTABLE - make the file executable #APR_FILE_ATTR_HIDDEN - make the file hidden This function should be used in preference to explicit manipulation of the file permissions, because the operations to provide these attributes are platform specific and may involve more than simply setting permission bits.

  **Call shape [`apr_file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L238):**

  ```lm2
  fs\apr\file_attrs_set(input_fname input_attributes input_attr_mask input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Platforms which do not implement this feature will return
  #APR_ENOTIMPL.

  </details>

  **C implementation — source variants:** [netware/filestat.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-141) · [os2/filestat.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-180) · [unix/filestat.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-184) · [win32/filestat.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-796)

  Source: [apr_file_io.h:862](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-862) · [LMX adapter: fs.lm2:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-224) · [apr_file_io.h:878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-878) · [LMX adapter: fs.lm2:224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-224)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b082afbc4ce7eb92).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L637)

  Give the specified apr file handle a new buffer It is possible to add a buffer to previously unbuffered file handles, the #APR_FOPEN_BUFFERED flag will be added to the file handle's flags. Likewise, with buffer=NULL and bufsize=0 arguments it is possible to make a previously buffered file handle unbuffered.

  **Call shape [`apr_file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L637):**

  ```lm2
  fs\apr\file_buffer_set(input_thefile input_buffer input_bufsize)
  ```

  **C implementation — source variants:** [os2/buffer.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fbuffer.c&lang=en#line-20) · [unix/buffer.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fbuffer.c&lang=en#line-21) · [win32/buffer.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fbuffer.c&lang=en#line-20)

  Source: [apr_file_io.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-655) · [LMX adapter: fs.lm2:625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-625) · [apr_file_io.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-666) · [LMX adapter: fs.lm2:625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-625)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ac9e30e222cf1ef1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L773)

  Return the data associated with the current file.

  **Call shape [`apr_file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L773):**

  ```lm2
  fs\apr\file_data_get(input_data input_key input_file)
  ```

  **C implementation:** [fileacc.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=en#line-108)

  Source: [apr_file_io.h:816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-816) · [LMX adapter: fs.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-763) · [apr_file_io.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-822) · [LMX adapter: fs.lm2:763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-763)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9492d6c0968a0290).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L574)

  Set the data associated with the current file.

  **Call shape [`apr_file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L574):**

  ```lm2
  fs\apr\file_data_set(input_file input_data input_key input_cleanup)
  ```

  **C implementation:** [fileacc.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=en#line-114)

  Source: [apr_file_io.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-825) · [LMX adapter: fs.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-562) · [apr_file_io.h:832](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-832) · [LMX adapter: fs.lm2:562](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-562)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1b34cac6d3ac8dda).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L1070)

  Retrieve the flags that were passed into apr_file_open() when the file was opened.

  **Result:** apr_int32_t the flags

  **Call shape [`apr_file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L1070):**

  ```lm2
  fs\apr\file_flags_get(input_f)
  ```

  <a id="worked-capi_1046752e221e8a0b"></a>
  **LMX example · `apr_file_flags_get`**

  Collect the inputs of `file_flags_get` in one method description.

  ```lm2
  ReadFileFlagsGet:
      @fs\apr\apr_file_t: f
      return: fs\apr\apr_int32_t
      run:
          return: fs\apr\file_flags_get(f)
  ```

  Calling `run` yields a `apr_int32_t` value that another method of the same input type can receive.

  **C implementation:** [fileacc.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=en#line-29)

  Source: [apr_file_io.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-943) · [LMX adapter: fs.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1062) · [apr_file_io.h:948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-948) · [LMX adapter: fs.lm2:1062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1062)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1046752e221e8a0b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L382)

  return the file name of the current file.

  **Call shape [`apr_file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L382):**

  ```lm2
  fs\apr\file_name_get(input_new_path input_thefile)
  ```

  **C implementation:** [fileacc.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=en#line-22)

  Source: [apr_file_io.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-808) · [LMX adapter: fs.lm2:374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-374) · [apr_file_io.h:813](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-813) · [LMX adapter: fs.lm2:374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-374)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5bd3395cb8ed3871).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L251)

  set the specified file's permission bits.

  **Call shape [`apr_file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L251):**

  ```lm2
  fs\apr\file_perms_set(input_fname input_perms)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Some platforms may not be able to apply all of the
  available permission bits; #APR_INCOMPLETE will be returned if some
  permissions are specified which could not be set.

  warning: Platforms which do not implement this feature will return
  #APR_ENOTIMPL.

  </details>

  **C implementation — source variants:** [netware/filestat.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-131) · [os2/filestat.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-128) · [unix/filestat.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-174) · [win32/filestat.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-567)

  Source: [apr_file_io.h:847](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-847) · [LMX adapter: fs.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-243) · [apr_file_io.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-859) · [LMX adapter: fs.lm2:243](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-243)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57f929965ebd4766).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L885)

  Move the specified file descriptor to a new pool Unlike apr_file_dup2(), this function doesn't do an OS dup() operation on the underlying descriptor; it just moves the descriptor's apr_file_t wrapper to a new pool. The new pool need not be an ancestor of old_file's pool. After calling this function, old_file may not be used

  **Call shape [`apr_file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L885):**

  ```lm2
  fs\apr\file_setaside(input_new_file input_old_file input_p)
  ```

  **C implementation — source variants:** [os2/filedup.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=en#line-85) · [unix/filedup.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=en#line-140) · [win32/filedup.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=en#line-189)

  Source: [apr_file_io.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-640) · [LMX adapter: fs.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-865) · [apr_file_io.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-651) · [LMX adapter: fs.lm2:865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-865)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_27b8c0e3e4ff41ed).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L468)

  Truncate the file's length to the specified offset The read/write file offset is repositioned to offset.

  **Call shape [`apr_file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L468):**

  ```lm2
  fs\apr\file_trunc(input_fp input_offset)
  ```

  **C implementation — source variants:** [os2/seek.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fseek.c&lang=en#line-107) · [unix/seek.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fseek.c&lang=en#line-99) · [win32/seek.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fseek.c&lang=en#line-157)

  Source: [apr_file_io.h:935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-935) · [LMX adapter: fs.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-460) · [apr_file_io.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-941) · [LMX adapter: fs.lm2:460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-460)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c74c947e0c5d767e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1551)

  Divide a physical drive into some partitions

  **Call shape [`f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1551):**

  ```lm2
  fs\fatfs\f_fdisk(input_pdrv input_ptbl input_work)
  ```

  **C implementation:** [ff.c:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6554)

  Source: [ff.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-351) · [LMX adapter: fs.lm2:1541](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1541) · [ff.c:6555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6555)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_ac57f737ccf36558).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1492)

  Set current code page

  **Call shape [`f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1492):**

  ```lm2
  fs\fatfs\f_setcp(input_cp)
  ```

  **C implementation:** [ff.c:7232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7232)

  Source: [ff.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-352) · [LMX adapter: fs.lm2:1486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1486) · [ff.c:7233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7233)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_162b2d1a5b8bec64).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2516)

  **Call shape [`gb_file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2516):**

  ```lm2
  fs\gb\file_free_contents(input_fc)
  ```

  **Implementation in header:** [gb.h:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8063) · [LMX adapter: fs.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2512)

  Source: [gb.h:2053](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2053) · [LMX adapter: fs.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2512)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_761b154322dc8fd6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2053 (gb: gb_file_free_contents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2053) · [LMX adapter: fs.lm2:2512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2512)

- [`fs\file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2470)

  **Call shape [`gb_file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2470):**

  ```lm2
  fs\gb\file_has_changed(input_file)
  ```

  **Implementation in header:** [gb.h:7806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7806) · [LMX adapter: fs.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2465)

  Source: [gb.h:2040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2040) · [LMX adapter: fs.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2465)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dee8d3e8285f6394).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2040 (gb: gb_file_has_changed)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2040) · [LMX adapter: fs.lm2:2465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2465)

- [`fs\file_move`](../../docs/core_catalog/bindings/fs.lm2#L2085)

  **Call shape [`gb_file_move`](../../docs/core_catalog/bindings/fs.lm2#L2085):**

  ```lm2
  fs\gb\file_move(input_existing_filename input_new_filename)
  ```

  **Implementation in header — source variants:** [gb.h:7950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7950) · [LMX adapter: fs.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2079) · [gb.h:8018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8018) · [LMX adapter: fs.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2079)

  Source: [gb.h:2060](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2060) · [LMX adapter: fs.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2079)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_474004d76d4a09e4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2060 (gb: gb_file_move)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2060) · [LMX adapter: fs.lm2:2079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2079)

- [`fs\file_name`](../../docs/core_catalog/bindings/fs.lm2#L2479)

  **Call shape [`gb_file_name`](../../docs/core_catalog/bindings/fs.lm2#L2479):**

  ```lm2
  fs\gb\file_name(input_file)
  ```

  **Implementation in header:** [gb.h:7804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7804) · [LMX adapter: fs.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2474)

  Source: [gb.h:2038](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2038) · [LMX adapter: fs.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2474)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ec3d9848c7b259b0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2038 (gb: gb_file_name)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2038) · [LMX adapter: fs.lm2:2474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2474)

- [`fs\file_new`](../../docs/core_catalog/bindings/fs.lm2#L2364)

  **Call shape [`gb_file_new`](../../docs/core_catalog/bindings/fs.lm2#L2364):**

  ```lm2
  fs\gb\file_new(input_file input_fd input_ops input_filename)
  ```

  **Implementation in header:** [gb.h:7684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7684) · [LMX adapter: fs.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2353)

  Source: [gb.h:2025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2025) · [LMX adapter: fs.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2353)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c4b9bf1c4e91af21).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2025 (gb: gb_file_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2025) · [LMX adapter: fs.lm2:2353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2353)

- [`fs\file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2390)

  **Call shape [`gb_file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2390):**

  ```lm2
  fs\gb\file_skip(input_file input_bytes)
  ```

  **Implementation in header:** [gb.h:7777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7777) · [LMX adapter: fs.lm2:2383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2383)

  Source: [gb.h:2032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2032) · [LMX adapter: fs.lm2:2383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2383)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6e2ddd6689a36a24).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2032 (gb: gb_file_skip)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2032) · [LMX adapter: fs.lm2:2383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2383)

<a id="purpose-reading"></a>
## Reading and seeking

Track the actual number of bytes read, which can be less than requested. Seeking changes the current file position; end of file and errors are checked according to the selected API.

| Arguments | Meaning and use |
| --- | --- |
| `file`, `thefile`, `fs`, `lfs`, `fh`, `fp`, `storage`, `dp` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filepath` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `buffer`, `size`, `len`, `buf`, `buff`, `nbytes`, `bytes_read`, `destination` | Destination buffer and requested byte count. Bytes_read/br or the API’s counter receives the actual count, which can be smaller than requested. |
| `offset`, `whence`, `ch`, `offs`, `off`, `ofs`, `fptr`, `where` | Seek offset and origin, or storage for one character. Zero_terminate requests NUL termination in the corresponding string-reading variant. |

- [`fs\ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3769)

  Synchronously read a file from a storage container into a client-provided buffer.

  **Result:** true if the file was read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3769):**

  ```lm2
  fs\sdl\ReadStorageFile(input_storage input_path input_destination input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The value of `length` must match the length of the file exactly; call
  SDL_GetStorageFileSize() to get this value. This behavior may be relaxed in
  a future release.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetStorageFileSize
  sa: SDL_StorageReady
  sa: SDL_WriteStorageFile

  </details>

  **C implementation:** [SDL_storage.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-244)

  Source: [SDL_storage.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-483) · [LMX adapter: fs.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3756) · [SDL_storage.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-504) · [LMX adapter: fs.lm2:3756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3756)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa12b3b3e250ad1a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadStorageFile](https://wiki.libsdl.org/SDL3/SDL_ReadStorageFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3839)

  Checks if the storage container is ready to use.

  **Result:** true if the container is ready, false otherwise.

  **Call shape [`SDL_StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3839):**

  ```lm2
  fs\sdl\StorageReady(input_storage)
  ```

  <a id="worked-capi_6408e5f648424621"></a>
  **LMX example · `SDL_StorageReady`**

  Record the answer from `StorageReady` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\StorageReady(storage)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  This function should be called in regular intervals until it returns true -
  however, it is not recommended to spinwait on this call, as the backend may
  depend on a synchronous message loop. You might instead poll this in your
  game's main loop while processing events and drawing a loading screen.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_storage.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-217)

  Source: [SDL_storage.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-452) · [LMX adapter: fs.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3823) · [SDL_storage.h:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-465) · [LMX adapter: fs.lm2:3823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3823)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6408e5f648424621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StorageReady](https://wiki.libsdl.org/SDL3/SDL_StorageReady) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4097)

  Check if EOF reached.

  **Call shape [`SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4097):**

  ```lm2
  fs\spiffs\SPIFFS_eof(input_fs input_fh)
  ```

  **C implementation:** [spiffs_hydrogen.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1238)

  Source: [spiffs.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-686) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082) · [spiffs.h:691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-691) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_cb9acf17835425ae).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:691 (spiffs: SPIFFS_eof)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-691) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

- [`fs\SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4246)

  Moves the read/write file offset. Resulting offset is returned or negative if error. lseek(fs, fd, 0, SPIFFS_SEEK_CUR) will thus return current offset.

  **Call shape [`SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4246):**

  ```lm2
  fs\spiffs\SPIFFS_lseek(input_fs input_fh input_offs input_whence)
  ```

  **C implementation:** [spiffs_hydrogen.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-599)

  Source: [spiffs.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-473) · [LMX adapter: fs.lm2:4231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4231) · [spiffs.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-483) · [LMX adapter: fs.lm2:4231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4231)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5cc8653fdc3557d3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:483 (spiffs: SPIFFS_lseek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-483) · [LMX adapter: fs.lm2:4231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4231)

- [`fs\SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4177)

  Reads from given filehandle.

  **Result:** number of bytes read, or -1 if error

  **Call shape [`SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4177):**

  ```lm2
  fs\spiffs\SPIFFS_read(input_fs input_fh input_buf input_len)
  ```

  **C implementation:** [spiffs_hydrogen.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-424)

  Source: [spiffs.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-453) · [LMX adapter: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4164) · [spiffs.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-461) · [LMX adapter: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4164)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5066c634cb8c45e1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:461 (spiffs: SPIFFS_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-461) · [LMX adapter: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4164)

- [`fs\SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L3905)

  Reads a directory into given spifs_dirent struct.

  **Result:** null if error or end of stream, else given dirent is returned

  **Call shape [`SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L3905):**

  ```lm2
  fs\spiffs\SPIFFS_readdir(input_d input_e)
  ```

  **C implementation:** [spiffs_hydrogen.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1103)

  Source: [spiffs.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-593) · [LMX adapter: fs.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3896) · [spiffs.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-599) · [LMX adapter: fs.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3896)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_b4ad350957b1335f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:599 (spiffs: SPIFFS_readdir)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-599) · [LMX adapter: fs.lm2:3896](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3896)

- [`fs\SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4128)

  Get position in file.

  **Call shape [`SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4128):**

  ```lm2
  fs\spiffs\SPIFFS_tell(input_fs input_fh)
  ```

  **C implementation:** [spiffs_hydrogen.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1262)

  Source: [spiffs.h:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-693) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082) · [spiffs.h:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-698) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_fd1061728c57b3a0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:698 (spiffs: SPIFFS_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-698) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

- [`fs\file_eof`](../../docs/core_catalog/bindings/fs.lm2#L1090)

  Are we at the end of the file Returns #APR_EOF if we are at the end of file, #APR_SUCCESS otherwise.

  **Call shape [`apr_file_eof`](../../docs/core_catalog/bindings/fs.lm2#L1090):**

  ```lm2
  fs\apr\file_eof(input_fptr)
  ```

  **C implementation — source variants:** [os2/open.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-216) · [unix/open.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-325) · [win32/open.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-671)

  Source: [apr_file_io.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-328) · [LMX adapter: fs.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1084) · [apr_file_io.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-333) · [LMX adapter: fs.lm2:1084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1084)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ac8f030924868b5c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_getc`](../../docs/core_catalog/bindings/fs.lm2#L744)

  Read a character from the specified file.

  **Call shape [`apr_file_getc`](../../docs/core_catalog/bindings/fs.lm2#L744):**

  ```lm2
  fs\apr\file_getc(input_ch input_thefile)
  ```

  **C implementation — source variants:** [os2/readwrite.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-249) · [unix/readwrite.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-301) · [win32/readwrite.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-557)

  Source: [apr_file_io.h:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-567) · [LMX adapter: fs.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-736) · [apr_file_io.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-572) · [LMX adapter: fs.lm2:736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-736)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_19695abc2f106907).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_gets`](../../docs/core_catalog/bindings/fs.lm2#L731)

  Read a line from the specified file The buffer will be NUL-terminated if any characters are stored. The newline at the end of the line will not be stripped.

  **Call shape [`apr_file_gets`](../../docs/core_catalog/bindings/fs.lm2#L731):**

  ```lm2
  fs\apr\file_gets(input_str input_len input_thefile)
  ```

  **C implementation — source variants:** [os2/readwrite.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-317) · [unix/readwrite.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-413) · [win32/readwrite.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-583)

  Source: [apr_file_io.h:581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-581) · [LMX adapter: fs.lm2:720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-720) · [apr_file_io.h:589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-589) · [LMX adapter: fs.lm2:720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-720)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d47bd9b96bb6d82a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_read`](../../docs/core_catalog/bindings/fs.lm2#L592)

  Read data from the specified file. apr_file_read() will read up to the specified number of bytes, but never more. If there isn't enough data to fill that number of bytes, all of the available data is read. The third argument is modified to reflect the number of bytes read. If a char was put back into the stream via ungetc, it will be the first character returned.

  **Call shape [`apr_file_read`](../../docs/core_catalog/bindings/fs.lm2#L592):**

  ```lm2
  fs\apr\file_read(input_thefile input_buf input_nbytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is not possible for both bytes to be read and an #APR_EOF
  or other error to be returned.  #APR_EINTR is never returned.

  </details>

  **C implementation — source variants:** [os2/readwrite.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-27) · [unix/readwrite.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-85) · [win32/readwrite.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-227)

  Source: [apr_file_io.h:436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-436) · [LMX adapter: fs.lm2:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-579) · [apr_file_io.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-453) · [LMX adapter: fs.lm2:579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7316e6875aa50689).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L557)

  Read data from the specified file, ensuring that the buffer is filled before returning. apr_file_read_full() will read up to the specified number of bytes, but never more. If there isn't enough data to fill that number of bytes, then the process/thread will block until it is available or EOF is reached. If a char was put back into the stream via ungetc, it will be the first character returned.

  **Call shape [`apr_file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L557):**

  ```lm2
  fs\apr\file_read_full(input_thefile input_buf input_nbytes input_bytes_read)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is possible for both bytes to be read and an error to be
  returned.  And if *bytes_read is less than nbytes, an accompanying
  error is _always_ returned.

  #APR_EINTR is never returned.

  </details>

  **C implementation:** [fullrw.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=en#line-20)

  Source: [apr_file_io.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-493) · [LMX adapter: fs.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-542) · [apr_file_io.h:513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-513) · [LMX adapter: fs.lm2:542](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-542)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_df6e4d6aaea5281c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L485)

  Move the read/write file offset to a specified byte within a file. #APR_SET -- set the offset to offset #APR_CUR -- add the offset to the current position #APR_END -- add the offset to the current file size The third argument is modified to be the offset the pointer was actually moved to.

  **Call shape [`apr_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L485):**

  ```lm2
  fs\apr\file_seek(input_thefile input_where input_offset)
  ```

  **C implementation — source variants:** [os2/seek.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fseek.c&lang=en#line-56) · [unix/seek.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fseek.c&lang=en#line-52) · [win32/seek.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fseek.c&lang=en#line-72)

  Source: [apr_file_io.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-676) · [LMX adapter: fs.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-473) · [apr_file_io.h:687](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-687) · [LMX adapter: fs.lm2:473](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-473)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12cbfb044421a2ec).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L219)

  Put a character back onto a specified stream.

  **Call shape [`apr_file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L219):**

  ```lm2
  fs\apr\file_ungetc(input_ch input_thefile)
  ```

  **C implementation — source variants:** [os2/readwrite.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-242) · [unix/readwrite.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-295) · [win32/readwrite.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-551)

  Source: [apr_file_io.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-574) · [LMX adapter: fs.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-204) · [apr_file_io.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-579) · [LMX adapter: fs.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-204)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_077f3893eb90d63e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1761)

  Get current directory

  **Call shape [`f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1761):**

  ```lm2
  fs\fatfs\f_getcwd(input_buff input_len)
  ```

  **C implementation:** [ff.c:4424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4424)

  Source: [ff.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-343) · [LMX adapter: fs.lm2:1753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1753) · [ff.c:4425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4425)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_7191cb83e00d0cab).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1776)

  Get a string from the file

  **Call shape [`f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1776):**

  ```lm2
  fs\fatfs\f_gets(input_buff input_len input_fp)
  ```

  **C implementation:** [ff.c:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6594)

  Source: [ff.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-356) · [LMX adapter: fs.lm2:1766](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1766) · [ff.c:6595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6595)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0f9485a2f0b0de64).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1667)

  Move file pointer of the file object

  **Call shape [`f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1667):**

  ```lm2
  fs\fatfs\f_lseek(input_fp input_ofs)
  ```

  **C implementation:** [ff.c:4560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4560)

  Source: [ff.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-327) · [LMX adapter: fs.lm2:1659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1659) · [ff.c:4561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4561)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_52fdb19ad85e85a2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_read`](../../docs/core_catalog/bindings/fs.lm2#L1733)

  Read data from the file

  **Call shape [`f_read`](../../docs/core_catalog/bindings/fs.lm2#L1733):**

  ```lm2
  fs\fatfs\f_read(input_fp input_buff input_btr input_br)
  ```

  **C implementation:** [ff.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4001)

  Source: [ff.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-325) · [LMX adapter: fs.lm2:1721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1721) · [ff.c:4005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4005)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_59fbb6e1ff4223b9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1610)

  Read a directory item

  **Call shape [`f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1610):**

  ```lm2
  fs\fatfs\f_readdir(input_dp input_fno)
  ```

  **C implementation:** [ff.c:4816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4816)

  Source: [ff.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-332) · [LMX adapter: fs.lm2:1595](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1595) · [ff.c:4817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4817)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_4d5f0efef7654c48).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_read`](../../docs/core_catalog/bindings/fs.lm2#L2426)

  **Call shape [`gb_file_read`](../../docs/core_catalog/bindings/fs.lm2#L2426):**

  ```lm2
  fs\gb\file_read(input_file input_buffer input_size)
  ```

  **Implementation in header:** [gb.h:7790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7790) · [LMX adapter: fs.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2417)

  Source: [gb.h:2035](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2035) · [LMX adapter: fs.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2417)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_144a5a6b55ac0d77).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2035 (gb: gb_file_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2035) · [LMX adapter: fs.lm2:2417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2417)

- [`fs\file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2442)

  **Call shape [`gb_file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2442):**

  ```lm2
  fs\gb\file_read_at(input_file input_buffer input_size input_offset)
  ```

  **Implementation in header:** [gb.h:7754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7754) · [LMX adapter: fs.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2431)

  Source: [gb.h:2028](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2028) · [LMX adapter: fs.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2431)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6df142cd4568c230).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2028 (gb: gb_file_read_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2028) · [LMX adapter: fs.lm2:2431](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2431)

- [`fs\file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2460)

  **Call shape [`gb_file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2460):**

  ```lm2
  fs\gb\file_read_at_check(input_file input_buffer input_size input_offset input_bytes_read)
  ```

  **Implementation in header:** [gb.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7743) · [LMX adapter: fs.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2447)

  Source: [gb.h:2026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2026) · [LMX adapter: fs.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2447)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4266d094b7a15631).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2026 (gb: gb_file_read_at_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2026) · [LMX adapter: fs.lm2:2447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2447)

- [`fs\file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2282)

  **Call shape [`gb_file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2282):**

  ```lm2
  fs\gb\file_read_contents(input_a input_zero_terminate input_filepath)
  ```

  **Implementation in header:** [gb.h:8040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8040) · [LMX adapter: fs.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2273)

  Source: [gb.h:2052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2052) · [LMX adapter: fs.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2273)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_116d1014a0058092).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2052 (gb: gb_file_read_contents)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2052) · [LMX adapter: fs.lm2:2273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2273)

- [`fs\gb\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2401)

  **Call shape [`gb_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2401):**

  ```lm2
  fs\gb\file_seek(input_file input_offset)
  ```

  **Implementation in header:** [gb.h:7762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7762) · [LMX adapter: fs.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2394)

  Source: [gb.h:2030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2030) · [LMX adapter: fs.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2394)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_50077bcd4d58b0e3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2030 (gb: gb_file_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2030) · [LMX adapter: fs.lm2:2394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2394)

- [`fs\file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2497)

  **Call shape [`gb_file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2497):**

  ```lm2
  fs\gb\file_seek_to_end(input_file)
  ```

  **Implementation in header:** [gb.h:7769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7769) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

  Source: [gb.h:2031](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2031) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0aaf7e7296ef4ae3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2031 (gb: gb_file_seek_to_end)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2031) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

- [`fs\file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2507)

  **Call shape [`gb_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2507):**

  ```lm2
  fs\gb\file_tell(input_file)
  ```

  **Implementation in header:** [gb.h:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7784) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

  Source: [gb.h:2033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2033) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_bc5e55abee7354fd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2033 (gb: gb_file_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2033) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

- [`fs\lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L3056)

  Read data from file

  **Call shape [`lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L3056):**

  ```lm2
  fs\littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Takes a buffer and size indicating where to store the read data.
  Returns the number of bytes read, or a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6219)

  Source: [lfs.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-610) · [LMX adapter: fs.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3044) · [lfs.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-614) · [LMX adapter: fs.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3044)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_10fd33f8982a93bb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:614 (littlefs: lfs_file_read)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-614) · [LMX adapter: fs.lm2:3044](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3044)

- [`fs\lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2927)

  Change the position of the file to the beginning of the file

  **Call shape [`lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2927):**

  ```lm2
  fs\littlefs\lfs_file_rewind(input_lfs input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Equivalent to lfs_file_seek(lfs, file, 0, LFS_SEEK_SET)
  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6305)

  Source: [lfs.h:648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-648) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912) · [lfs.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-652) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_1ce652a11d5ec996).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:652 (littlefs: lfs_file_rewind)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-652) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

- [`fs\lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3039)

  Change the position of the file

  **Call shape [`lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3039):**

  ```lm2
  fs\littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The change in position is determined by the offset and whence flag.
  Returns the new position of the file, or a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6255)

  Source: [lfs.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-628) · [LMX adapter: fs.lm2:3027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3027) · [lfs.h:632](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-632) · [LMX adapter: fs.lm2:3027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3027)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_fd0262a1d612a677).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:632 (littlefs: lfs_file_seek)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-632) · [LMX adapter: fs.lm2:3027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3027)

- [`fs\lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2953)

  Return the position of the file

  **Call shape [`lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2953):**

  ```lm2
  fs\littlefs\lfs_file_tell(input_lfs input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Equivalent to lfs_file_seek(lfs, file, 0, LFS_SEEK_CUR)
  Returns the position of the file, or a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6290)

  Source: [lfs.h:642](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-642) · [LMX adapter: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938) · [lfs.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-646) · [LMX adapter: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_695b3e309f358952).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:646 (littlefs: lfs_file_tell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-646) · [LMX adapter: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938)

<a id="example-capi_5066c634cb8c45e1"></a>
### LMX example · `SPIFFS_read`

Open a file containing `LMX` on a mounted SPIFFS filesystem. Supply a three-byte buffer and start at offset 0.

```lm2
ReadThreeBytes:
    @fs\spiffs\spiffs: filesystem
    fs\spiffs\spiffs_file: file
    @: buffer
    return: fs\spiffs\s32_t
    run:
        fs\spiffs\s32_t: count := 3
        return: fs\spiffs\SPIFFS_read(filesystem file buffer count)
```

The result is 3, the actual length read. The buffer holds the letters L, M and X.

[`SPIFFS_read`](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5066c634cb8c45e1) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2#L76) · [Call check](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2#L100)

**Practical examples**

- [Persist a SPIFFS file in a flash model](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#scenario-more_data_spiffs_remount)

<a id="example-capi_59fbb6e1ff4223b9"></a>
### LMX example · `f_read`

A FatFs file contains the three bytes `LMX`. Request four bytes from the start and provide a four-byte buffer and a count field.

```lm2
ReadShortFile:
    @fs\fatfs\FIL: file
    @: buffer
    @fs\fatfs\UINT: bytesRead
    return: fs\fatfs\FRESULT
    run:
        fs\fatfs\UINT: capacity := 4
        return: fs\fatfs\f_read(file buffer capacity bytesRead)
```

Status `FR_OK` (0) means success. The count is 3 because the read reached end of file. Process only those three bytes.

[`f_read`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_59fbb6e1ff4223b9) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2#L77) · [Call check](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2#L108)

**Practical examples**

- [Store a FAT file on a memory-backed disk](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#scenario-more_data_fatfs_memory_disk)

<a id="purpose-writing"></a>
## Writing and modifying files

Writing transfers bytes to a file and reports its result. Flush or sync persists buffered changes; truncation, renaming and removal are separate operations.

| Arguments | Meaning and use |
| --- | --- |
| `thefile`, `file`, `fp`, `fs`, `lfs`, `fh`, `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `oldpath`, `newpath`, `from_path`, `to_path`, `filename` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `size`, `buffer`, `nbytes`, `buf`, `bytes_written`, `vec`, `nvec`, `source` | Source bytes and count; bytes_written/bf receives the actual count written. Vec/nvec supplies a buffer array for writev. |
| `str`, `offset`, `varargs`, `fsz`, `new_size`, `format`, `ch` | Write position or a new file size; format/varargs and str/ch supplies formatted text, a string or a character. |

- [`fs\CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3485)

  Copy a file.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3485):**

  ```lm2
  fs\sdl\CopyFile(input_oldpath input_newpath)
  ```

  <a id="worked-capi_488ec7a9ef294808"></a>
  **LMX example · `SDL_CopyFile`**

  Record the answer from `CopyFile` and count true results.

  ```lm2
  int: matches := 0
  native_bool: flag := fs\sdl\CopyFile(oldpath newpath)
  if: flag
      matches += 1
  ```

  After this call the count is 1 for true and 0 for false.

  <details>
  <summary>Details from the library documentation</summary>

  If the file at `newpath` already exists, it will be overwritten with the
  contents of the file at `oldpath`.

  This function will block until the copy is complete, which might be a
  significant time for large files on slow disks. On some platforms, the copy
  can be handed off to the OS itself, but on others SDL might just open both
  paths, and read from one and write to the other.

  Note that this is not an atomic operation! If something tries to read from
  `newpath` while the copy is in progress, it will see an incomplete copy of
  the data, and if the calling thread terminates (or the power goes out)
  during the copy, `newpath`'s previous contents will be gone, replaced with
  an incomplete copy of the data. To avoid this risk, it is recommended that
  the app copy to a temporary file in the same directory as `newpath`, and if
  the copy is successful, use SDL_RenamePath() to replace `newpath` with the
  temporary file. This will ensure that reads of `newpath` will either see a
  complete copy of the data, or it will see the pre-copy state of `newpath`.

  This function attempts to synchronize the newly-copied data to disk before
  returning, if the platform allows it, so that the renaming trick will not
  have a problem in a system crash or power failure, where the file could be
  renamed but the contents never made it from the system file cache to the
  physical disk.

  If the copy fails for any reason, the state of `newpath` is undefined. It
  might be half a copy, it might be the untouched data of what was already
  there, or it might be a zero-byte file, etc.

  threadsafety: It is safe to call this function from any thread, but this
  operation is not atomic, so the app might need to protect
  access to specific paths from other threads if appropriate.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_filesystem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-47)

  Source: [SDL_filesystem.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-412) · [LMX adapter: fs.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3477) · [SDL_filesystem.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_filesystem.h&lang=en#line-454) · [LMX adapter: fs.lm2:3477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3477)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_488ec7a9ef294808).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CopyFile](https://wiki.libsdl.org/SDL3/SDL_CopyFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3669)

  Copy a file in a writable storage container.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3669):**

  ```lm2
  fs\sdl\CopyStorageFile(input_storage input_oldpath input_newpath)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_StorageReady

  </details>

  **C implementation:** [SDL_storage.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-363)

  Source: [SDL_storage.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-596) · [LMX adapter: fs.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3659) · [SDL_storage.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-609) · [LMX adapter: fs.lm2:3659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3659)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_591e50dac0874ec8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CopyStorageFile](https://wiki.libsdl.org/SDL3/SDL_CopyStorageFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3717)

  Synchronously write a file from client memory into a storage container.

  **Result:** true if the file was written or false on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3717):**

  ```lm2
  fs\sdl\WriteStorageFile(input_storage input_path input_source input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetStorageSpaceRemaining
  sa: SDL_ReadStorageFile
  sa: SDL_StorageReady

  </details>

  **C implementation:** [SDL_storage.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-265)

  Source: [SDL_storage.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-506) · [LMX adapter: fs.lm2:3704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3704) · [SDL_storage.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-522) · [LMX adapter: fs.lm2:3704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95b9256cd3268895).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteStorageFile](https://wiki.libsdl.org/SDL3/SDL_WriteStorageFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4104)

  Flushes all pending write operations from cache for given file

  **Call shape [`SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4104):**

  ```lm2
  fs\spiffs\SPIFFS_fflush(input_fs input_fh)
  ```

  **C implementation:** [spiffs_hydrogen.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-877)

  Source: [spiffs.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-524) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082) · [spiffs.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-529) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_cbcbaa717885764c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:529 (spiffs: SPIFFS_fflush)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-529) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

- [`fs\SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4111)

  Removes a file by filehandle

  **Call shape [`SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4111):**

  ```lm2
  fs\spiffs\SPIFFS_fremove(input_fs input_fh)
  ```

  **C implementation:** [spiffs_hydrogen.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-694)

  Source: [spiffs.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-492) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082) · [spiffs.h:497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-497) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_b0f084af325fcfbc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:497 (spiffs: SPIFFS_fremove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-497) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4262)

  Truncates a file at given size

  **Result:** 0 on success, error code otherwise

  **Call shape [`SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4262):**

  ```lm2
  fs\spiffs\SPIFFS_ftruncate(input_fs input_fh input_new_size)
  ```

  **C implementation:** [spiffs_hydrogen.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-729)

  Source: [spiffs.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-499) · [LMX adapter: fs.lm2:4251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4251) · [spiffs.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-506) · [LMX adapter: fs.lm2:4251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4251)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_00062190d14f2844).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:506 (spiffs: SPIFFS_ftruncate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-506) · [LMX adapter: fs.lm2:4251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4251)

- [`fs\SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L3918)

  Removes a file by path

  **Call shape [`SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L3918):**

  ```lm2
  fs\spiffs\SPIFFS_remove(input_fs input_path)
  ```

  **C implementation:** [spiffs_hydrogen.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-651)

  Source: [spiffs.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-485) · [LMX adapter: fs.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3910) · [spiffs.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-490) · [LMX adapter: fs.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3910)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_d73c4f68368b6d7d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:490 (spiffs: SPIFFS_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-490) · [LMX adapter: fs.lm2:3910](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3910)

- [`fs\SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L3932)

  Renames a file

  **Call shape [`SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L3932):**

  ```lm2
  fs\spiffs\SPIFFS_rename(input_fs input_old input_newPath)
  ```

  **C implementation:** [spiffs_hydrogen.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-915)

  Source: [spiffs.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-538) · [LMX adapter: fs.lm2:3923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3923) · [spiffs.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-544) · [LMX adapter: fs.lm2:3923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3923)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_4fdf5f03beb3949b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:544 (spiffs: SPIFFS_rename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-544) · [LMX adapter: fs.lm2:3923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3923)

- [`fs\SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4187)

  Writes to given filehandle.

  **Result:** number of bytes written, or -1 if error

  **Call shape [`SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4187):**

  ```lm2
  fs\spiffs\SPIFFS_write(input_fs input_fh input_buf input_len)
  ```

  **C implementation:** [spiffs_hydrogen.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-458)

  Source: [spiffs.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-463) · [LMX adapter: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4164) · [spiffs.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-471) · [LMX adapter: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4164)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9d3ee9e9dc17d877).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:471 (spiffs: SPIFFS_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-471) · [LMX adapter: fs.lm2:4164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4164)

  <a id="scenario-more_data_spiffs_remount"></a>
  **Persist a SPIFFS file in a flash model**

  Connect SPIFFS to a memory array through read, program and erase callbacks. The first mount reports an unformatted device, which can then be formatted.

  ```lm3
  include: "../bindings/fs.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_spiffs.lm2"

  SpiffsRemount:
      return: int
      run:
          fs\spiffs\spiffs: filesystem
          fs\spiffs\spiffs_config: options
          fs\spiffs\spiffs_file: file
          [512]uint8_t: work
          [6]char: output
          Standard\memset(@output[0], 0, 6)
          @:
              descriptors := Standard\malloc(4096)
              cache := Standard\malloc(4096)
          Standard\assert(descriptors != 0 && cache != 0)
          Standard\memset(@filesystem, 0, sizeof(filesystem))
          Standard\memset(@options, 0, sizeof(options))
          SpiffsNative\resetMemoryDevice()
          options\phys_size := SpiffsNative\memoryDeviceSize()
          options\phys_erase_block := 4096
          options\log_block_size := 4096
          options\log_page_size := 256
          options\hal_read_f := SpiffsNative\readCallback()
          options\hal_write_f := SpiffsNative\writeCallback()
          options\hal_erase_f := SpiffsNative\eraseCallback()
          Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_ERR_NOT_A_FS())
          Standard\assert(fs\SPIFFS_format(@filesystem) = SpiffsNative\SPIFFS_OK())
          Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_OK())
          file := fs\SPIFFS_open(@filesystem, "sample", SpiffsNative\SPIFFS_CREAT() | SpiffsNative\SPIFFS_RDWR(), 0)
          Standard\assert(file >= 0)
          Standard\assert(fs\SPIFFS_write(@filesystem, file, "flash", 5) = 5)
          Standard\assert(fs\SPIFFS_close(@filesystem, file) = SpiffsNative\SPIFFS_OK())
          fs\SPIFFS_unmount(@filesystem)
          Standard\assert(fs\SPIFFS_mount(@filesystem, @options, @work[0], descriptors, 4096, cache, 4096, 0) = SpiffsNative\SPIFFS_OK())
          file := fs\SPIFFS_open(@filesystem, "sample", SpiffsNative\SPIFFS_RDONLY(), 0)
          Standard\assert(file >= 0)
          Standard\assert(fs\SPIFFS_read(@filesystem, file, @output[0], 5) = 5 && Standard\strcmp(@output[0], "flash") = 0)
          Standard\assert(fs\SPIFFS_close(@filesystem, file) = SpiffsNative\SPIFFS_OK())
          fs\SPIFFS_unmount(@filesystem)
          Standard\free(cache)
          Standard\free(descriptors)
          Standard\puts("SPIFFS after remount: flash")
          return: 0
  ```

  Write flash, unmount and recover the value after mounting again. Allocate descriptor and cache buffers with malloc for suitable alignment and release them after unmounting.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_spiffs_remount.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_spiffs_remount.lm3&lang=en&ref=main#line-1)

- [`fs\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L335)

  Copy the specified file to another file. The new file does not need to exist, it will be created if required.

  **Call shape [`apr_file_copy`](../../docs/core_catalog/bindings/fs.lm2#L335):**

  ```lm2
  fs\apr\file_copy(input_from_path input_to_path input_perms input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: If the new file already exists, its contents will be overwritten.

  </details>

  **C implementation:** [copy.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fcopy.c&lang=en#line-99)

  Source: [apr_file_io.h:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-291) · [LMX adapter: fs.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-309) · [apr_file_io.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-303) · [LMX adapter: fs.lm2:309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-309)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_622f6a0911a2975c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L1110)

  Transfer all file modified data to disk.

  **Call shape [`apr_file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L1110):**

  ```lm2
  fs\apr\file_datasync(input_thefile)
  ```

  **C implementation — source variants:** [os2/readwrite.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-312) · [unix/readwrite.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-377) · [win32/readwrite.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-729)

  Source: [apr_file_io.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-611) · [LMX adapter: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1104) · [apr_file_io.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-615) · [LMX adapter: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0a844364560d5893).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_flush`](../../docs/core_catalog/bindings/fs.lm2#L1116)

  Flush the file's buffer.

  **Call shape [`apr_file_flush`](../../docs/core_catalog/bindings/fs.lm2#L1116):**

  ```lm2
  fs\apr\file_flush(input_thefile)
  ```

  **C implementation — source variants:** [os2/readwrite.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-284) · [unix/readwrite.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-338) · [win32/readwrite.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-689)

  Source: [apr_file_io.h:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-599) · [LMX adapter: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1104) · [apr_file_io.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-603) · [LMX adapter: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_16b398c43792622f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_link`](../../docs/core_catalog/bindings/fs.lm2#L199)

  Create a hard link to the specified file. Both files must reside on the same device.

  **Call shape [`apr_file_link`](../../docs/core_catalog/bindings/fs.lm2#L199):**

  ```lm2
  fs\apr\file_link(input_from_path input_to_path)
  ```

  **C implementation — source variants:** [unix/open.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-409) · [win32/open.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-588)

  Source: [apr_file_io.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-282) · [LMX adapter: fs.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-192) · [apr_file_io.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-288) · [LMX adapter: fs.lm2:192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-192)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7a67f89a6fdcaa8e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6556b8497bfb4ee7)

  Write a string to a file using a printf format. ... The values to substitute in the format string

  **Result:** The number of bytes written

  **Call form `apr_file_printf`:** variadic arguments require a finite typed specialization

  **C implementation — source variants:** [os2/readwrite.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-353) · [unix/readwrite.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-512) · [win32/readwrite.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-752)

  Source: [apr_file_io.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-836) · [LMX description: platform_extra_apr.lmx:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=en#line-378) · [apr_file_io.h:843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-843) · [LMX description: platform_extra_apr.lmx:378](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fplatform_extra_apr.lmx&lang=en#line-378)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6556b8497bfb4ee7).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_putc`](../../docs/core_catalog/bindings/fs.lm2#L212)

  Write a character into the specified file.

  **Call shape [`apr_file_putc`](../../docs/core_catalog/bindings/fs.lm2#L212):**

  ```lm2
  fs\apr\file_putc(input_ch input_thefile)
  ```

  **C implementation — source variants:** [os2/readwrite.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-222) · [unix/readwrite.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-288) · [win32/readwrite.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-544)

  Source: [apr_file_io.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-560) · [LMX adapter: fs.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-204) · [apr_file_io.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-565) · [LMX adapter: fs.lm2:204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-204)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dabc8e32d904d8aa).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_puts`](../../docs/core_catalog/bindings/fs.lm2#L408)

  Write the string into the specified file.

  **Call shape [`apr_file_puts`](../../docs/core_catalog/bindings/fs.lm2#L408):**

  ```lm2
  fs\apr\file_puts(input_str input_thefile)
  ```

  **C implementation — source variants:** [os2/readwrite.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-275) · [unix/readwrite.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-308) · [win32/readwrite.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-576)

  Source: [apr_file_io.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-592) · [LMX adapter: fs.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-400) · [apr_file_io.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-597) · [LMX adapter: fs.lm2:400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-400)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8b179abc63941d00).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L441)

  Delete the specified file. If the file is open, it won't be removed until all instances are closed.

  **Call shape [`apr_file_remove`](../../docs/core_catalog/bindings/fs.lm2#L441):**

  ```lm2
  fs\apr\file_remove(input_path input_pool)
  ```

  **C implementation — source variants:** [os2/open.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-154) · [unix/open.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-258) · [win32/open.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-508)

  Source: [apr_file_io.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-260) · [LMX adapter: fs.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-425) · [apr_file_io.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-267) · [LMX adapter: fs.lm2:425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-425)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_70800fd3450d4b86).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_rename`](../../docs/core_catalog/bindings/fs.lm2#L349)

  Rename the specified file.

  **Call shape [`apr_file_rename`](../../docs/core_catalog/bindings/fs.lm2#L349):**

  ```lm2
  fs\apr\file_rename(input_from_path input_to_path input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: If a file exists at the new location, then it will be
  overwritten.  Moving files or directories across devices may not be
  possible.

  </details>

  **C implementation — source variants:** [os2/open.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-162) · [unix/open.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-268) · [win32/open.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-531)

  Source: [apr_file_io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-269) · [LMX adapter: fs.lm2:340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-340) · [apr_file_io.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-278) · [LMX adapter: fs.lm2:340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-340)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_03437c3735bb5f9b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_sync`](../../docs/core_catalog/bindings/fs.lm2#L1122)

  Transfer all file modified data and metadata to disk.

  **Call shape [`apr_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L1122):**

  ```lm2
  fs\apr\file_sync(input_thefile)
  ```

  **C implementation — source variants:** [os2/readwrite.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-307) · [unix/readwrite.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-353) · [win32/readwrite.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-714)

  Source: [apr_file_io.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-605) · [LMX adapter: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1104) · [apr_file_io.h:609](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-609) · [LMX adapter: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2eba101bfc2753c6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_write`](../../docs/core_catalog/bindings/fs.lm2#L522)

  Write data to the specified file. apr_file_write() will write up to the specified number of bytes, but never more. If the OS cannot write that many bytes, it will write as many as it can. The third argument is modified to reflect the * number of bytes written.

  **Call shape [`apr_file_write`](../../docs/core_catalog/bindings/fs.lm2#L522):**

  ```lm2
  fs\apr\file_write(input_thefile input_buf input_nbytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is possible for both bytes to be written and an error to
  be returned.  #APR_EINTR is never returned.

  </details>

  **C implementation — source variants:** [os2/readwrite.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-125) · [unix/readwrite.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-147) · [win32/readwrite.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-368)

  Source: [apr_file_io.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-456) · [LMX adapter: fs.lm2:510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-510) · [apr_file_io.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-471) · [LMX adapter: fs.lm2:510](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-510)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bb33ed27d5708a6e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L505)

  Write data to the specified file, ensuring that all of the data is written before returning. apr_file_write_full() will write up to the specified number of bytes, but never more. If the OS cannot write that many bytes, the process/thread will block until they can be written. Exceptional error such as "out of space" or "pipe closed" will terminate with an error.

  **Call shape [`apr_file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L505):**

  ```lm2
  fs\apr\file_write_full(input_thefile input_buf input_nbytes input_bytes_written)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is possible for both bytes to be written and an error to
  be returned.  And if *bytes_written is less than nbytes, an
  accompanying error is _always_ returned.

  #APR_EINTR is never returned.

  </details>

  **C implementation:** [fullrw.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=en#line-42)

  Source: [apr_file_io.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-517) · [LMX adapter: fs.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-490) · [apr_file_io.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-537) · [LMX adapter: fs.lm2:490](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-490)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_defbdecafd6ab312).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_writev`](../../docs/core_catalog/bindings/fs.lm2#L656)

  Write data from iovec array to the specified file. It is possible for both bytes to be written and an error to be returned. #APR_EINTR is never returned.

  **Call shape [`apr_file_writev`](../../docs/core_catalog/bindings/fs.lm2#L656):**

  ```lm2
  fs\apr\file_writev(input_thefile input_vec input_nvec input_nbytes)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  apr_file_writev() is available even if the underlying
  operating system doesn't provide writev().

  </details>

  **C implementation — source variants:** [os2/readwrite.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-198) · [unix/readwrite.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-227) · [win32/readwrite.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-521)

  Source: [apr_file_io.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-474) · [LMX adapter: fs.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-642) · [apr_file_io.h:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-489) · [LMX adapter: fs.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-642)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3886f11bc50ef52a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L667)

  Write data from iovec array to the specified file, ensuring that all of the data is written before returning. apr_file_writev_full() is available even if the underlying operating system doesn't provide writev().

  **Call shape [`apr_file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L667):**

  ```lm2
  fs\apr\file_writev_full(input_thefile input_vec input_nvec input_nbytes)
  ```

  **C implementation:** [fullrw.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=en#line-65)

  Source: [apr_file_io.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-543) · [LMX adapter: fs.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-642) · [apr_file_io.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-556) · [LMX adapter: fs.lm2:642](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-642)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_263aea955ed78401).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1682)

  Allocate a contiguous block to the file

  **Call shape [`f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1682):**

  ```lm2
  fs\fatfs\f_expand(input_fp input_fsz input_opt)
  ```

  **C implementation:** [ff.c:5731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5731)

  Source: [ff.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-348) · [LMX adapter: fs.lm2:1672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1672) · [ff.c:5732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5732)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_d54c3636327add94).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1716)

  Forward data to the stream

  **Call shape [`f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1716):**

  ```lm2
  fs\fatfs\f_forward(input_fp input_func input_btf input_bf)
  ```

  **C implementation:** [ff.c:5827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5827)

  Source: [ff.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-347) · [LMX adapter: fs.lm2:1704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1704) · [ff.c:5831](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5831)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_b164a46a855ab0ee).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_printf`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_2dd15c3e258451ba)

  Put a formatted string to the file

  **Call form `f_printf`:** variadic arguments require a finite typed specialization

  **C implementation:** [ff.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7063)

  Source: [ff.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-355) · [LMX description: storage_extra_fatfs.lmx:73](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fstorage_extra_fatfs.lmx&lang=en#line-73) · [ff.c:7064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7064)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_2dd15c3e258451ba).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1577)

  Put a character to the file

  **Call shape [`f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1577):**

  ```lm2
  fs\fatfs\f_putc(input_c input_fp)
  ```

  **C implementation:** [ff.c:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6900)

  Source: [ff.h:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-353) · [LMX adapter: fs.lm2:1569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1569) · [ff.c:6901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6901)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0a164f301bf89b8c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1818)

  Put a string to the file

  **Call shape [`f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1818):**

  ```lm2
  fs\fatfs\f_puts(input_str input_cp)
  ```

  **C implementation:** [ff.c:6920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6920)

  Source: [ff.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-354) · [LMX adapter: fs.lm2:1810](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1810) · [ff.c:6922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6922)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_d1566d0689001688).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1952)

  Rename/Move a file or directory

  **Call shape [`f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1952):**

  ```lm2
  fs\fatfs\f_rename(input_path_old input_path_new)
  ```

  **C implementation:** [ff.c:5266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5266)

  Source: [ff.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-337) · [LMX adapter: fs.lm2:1945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1945) · [ff.c:5268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5268)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_88250c5e2d917287).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1924)

  Flush cached data of the writing file

  **Call shape [`f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1924):**

  ```lm2
  fs\fatfs\f_sync(input_fp)
  ```

  **C implementation:** [ff.c:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4223)

  Source: [ff.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-329) · [LMX adapter: fs.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1912) · [ff.c:4224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4224)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_70c715ab40f8b4d8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1930)

  Truncate the file

  **Call shape [`f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1930):**

  ```lm2
  fs\fatfs\f_truncate(input_fp)
  ```

  **C implementation:** [ff.c:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5041)

  Source: [ff.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-328) · [LMX adapter: fs.lm2:1912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1912) · [ff.c:5042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5042)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_414c58f1bb7b512d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1980)

  Delete an existing file or directory

  **Call shape [`f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1980):**

  ```lm2
  fs\fatfs\f_unlink(input_path)
  ```

  **C implementation:** [ff.c:5092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5092)

  Source: [ff.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-336) · [LMX adapter: fs.lm2:1956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1956) · [ff.c:5093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5093)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_cb32b6184aa1540f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_write`](../../docs/core_catalog/bindings/fs.lm2#L1699)

  Write data to the file

  **Call shape [`f_write`](../../docs/core_catalog/bindings/fs.lm2#L1699):**

  ```lm2
  fs\fatfs\f_write(input_fp input_buff input_btw input_bw)
  ```

  **C implementation:** [ff.c:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4102)

  Source: [ff.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-326) · [LMX adapter: fs.lm2:1687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1687) · [ff.c:4105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4105)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_39ebf2fc77beda30).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

  <a id="scenario-more_data_fatfs_memory_disk"></a>
  **Store a FAT file on a memory-backed disk**

  Format an array as a FAT volume and attach it through sector callbacks. Each sector contains 512 bytes and bounds checks keep access within the allocated disk.

  ```lm3
  include: "../bindings/fs.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_fatfs.lm2"

  FatfsMemoryDisk:
      return: int
      run:
          fs\fatfs\FATFS: filesystem
          fs\fatfs\FIL: file
          FatfsNative\FormatOptions: options
          Standard\memset(@options, 0, sizeof(options))
          [4096]uint8_t: work
          [6]char: output
          Standard\memset(@output[0], 0, 6)
          uint: transferred := 0
          options\fmt := FatfsNative\FM_FAT() | FatfsNative\FM_SFD()
          FatfsNative\resetMemoryDisk()
          Standard\assert(fs\f_mkfs("0:", @options, @work[0], 4096) = FatfsNative\FR_OK())
          Standard\assert(fs\f_mount(@filesystem, "0:", 1) = FatfsNative\FR_OK())
          Standard\assert(fs\f_open(@file, "0:/VALUE.TXT", FatfsNative\FA_CREATE_ALWAYS() | FatfsNative\FA_WRITE()) = FatfsNative\FR_OK())
          Standard\assert(fs\f_write(@file, "hello", 5, @transferred) = FatfsNative\FR_OK() && transferred = 5)
          Standard\assert(fs\f_close(@file) = FatfsNative\FR_OK() && fs\f_mount(0, "0:", 0) = FatfsNative\FR_OK())
          Standard\assert(fs\f_mount(@filesystem, "0:", 1) = FatfsNative\FR_OK())
          Standard\assert(fs\f_open(@file, "0:/VALUE.TXT", FatfsNative\FA_READ()) = FatfsNative\FR_OK())
          Standard\assert(fs\f_read(@file, @output[0], 5, @transferred) = FatfsNative\FR_OK() && transferred = 5)
          Standard\assert(Standard\strcmp(@output[0], "hello") = 0)
          Standard\assert(fs\f_close(@file) = FatfsNative\FR_OK() && fs\f_mount(0, "0:", 0) = FatfsNative\FR_OK())
          Standard\puts("FAT memory disk VALUE.TXT: hello")
          return: 0
  ```

  Write hello to VALUE.TXT, remount the volume and read back five bytes. Verify transferred byte counts separately from each operation’s success code.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fatfs_memory_disk.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_fatfs_memory_disk.lm3&lang=en&ref=main#line-1)

- [`fs\gb\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2268)

  **Call shape [`gb_file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2268):**

  ```lm2
  fs\gb\file_copy(input_existing_filename input_new_filename input_fail_if_exists)
  ```

  **Implementation in header — source variants:** [gb.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7931) · [LMX adapter: fs.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2260) · [gb.h:7998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7998) · [LMX adapter: fs.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2260)

  Source: [gb.h:2059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2059) · [LMX adapter: fs.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2260)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1559058ac8a22cb6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2059 (gb: gb_file_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2059) · [LMX adapter: fs.lm2:2260](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2260)

- [`fs\gb\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2094)

  **Call shape [`gb_file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2094):**

  ```lm2
  fs\gb\file_remove(input_filename)
  ```

  **Implementation in header — source variants:** [gb.h:7969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7969) · [LMX adapter: fs.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2089) · [gb.h:8025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8025) · [LMX adapter: fs.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2089)

  Source: [gb.h:2061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2061) · [LMX adapter: fs.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2089)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a60b72607ee02635).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2061 (gb: gb_file_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2061) · [LMX adapter: fs.lm2:2089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2089)

- [`fs\file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2412)

  **Call shape [`gb_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2412):**

  ```lm2
  fs\gb\file_truncate(input_file input_size)
  ```

  **Implementation in header — source variants:** [gb.h:7841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7841) · [LMX adapter: fs.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2405) · [gb.h:7894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7894) · [LMX adapter: fs.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2405)

  Source: [gb.h:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2039) · [LMX adapter: fs.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2405)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7fa0e0d40894c993).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2039 (gb: gb_file_truncate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2039) · [LMX adapter: fs.lm2:2405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2405)

- [`fs\gb\file_write`](../../docs/core_catalog/bindings/fs.lm2#L2314)

  **Call shape [`gb_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2314):**

  ```lm2
  fs\gb\file_write(input_file input_buffer input_size)
  ```

  **Implementation in header:** [gb.h:7791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7791) · [LMX adapter: fs.lm2:2305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2305)

  Source: [gb.h:2036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2036) · [LMX adapter: fs.lm2:2305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2305)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e49789aceb5d7098).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2036 (gb: gb_file_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2036) · [LMX adapter: fs.lm2:2305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2305)

- [`fs\file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2330)

  **Call shape [`gb_file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2330):**

  ```lm2
  fs\gb\file_write_at(input_file input_buffer input_size input_offset)
  ```

  **Implementation in header:** [gb.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7758) · [LMX adapter: fs.lm2:2319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2319)

  Source: [gb.h:2029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2029) · [LMX adapter: fs.lm2:2319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2319)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_96319c4b6766be36).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2029 (gb: gb_file_write_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2029) · [LMX adapter: fs.lm2:2319](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2319)

- [`fs\file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2348)

  **Call shape [`gb_file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2348):**

  ```lm2
  fs\gb\file_write_at_check(input_file input_buffer input_size input_offset input_bytes_written)
  ```

  **Implementation in header:** [gb.h:7748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7748) · [LMX adapter: fs.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2335)

  Source: [gb.h:2027](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2027) · [LMX adapter: fs.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2335)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_24ae88842ef7d9bb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2027 (gb: gb_file_write_at_check)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2027) · [LMX adapter: fs.lm2:2335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2335)

- [`fs\lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L2934)

  Synchronize a file on storage

  **Call shape [`lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L2934):**

  ```lm2
  fs\littlefs\lfs_file_sync(input_lfs input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Any pending writes are written out to storage.
  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6203)

  Source: [lfs.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-604) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912) · [lfs.h:608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-608) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_fbd86351756b9f08).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:608 (littlefs: lfs_file_sync)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-608) · [LMX adapter: fs.lm2:2912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2912)

- [`fs\lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L3022)

  Truncates the size of the file to the specified size

  **Call shape [`lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L3022):**

  ```lm2
  fs\littlefs\lfs_file_truncate(input_lfs input_file input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6273)

  Source: [lfs.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-636) · [LMX adapter: fs.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3012) · [lfs.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-639) · [LMX adapter: fs.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3012)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_aaa6f67f738228e6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:639 (littlefs: lfs_file_truncate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-639) · [LMX adapter: fs.lm2:3012](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3012)

- [`fs\lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L3007)

  Write data to file

  **Call shape [`lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L3007):**

  ```lm2
  fs\littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Takes a buffer and size indicating the data to write. The file will not
  actually be updated on the storage until either sync or close is called.

  Returns the number of bytes written, or a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6237)

  Source: [lfs.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-618) · [LMX adapter: fs.lm2:2995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2995) · [lfs.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-624) · [LMX adapter: fs.lm2:2995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2995)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_9de086690de004a7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:624 (littlefs: lfs_file_write)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-624) · [LMX adapter: fs.lm2:2995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2995)

  <a id="scenario-more_data_littlefs_remount"></a>
  **Keep a littlefs file across remounting**

  Create littlefs on a flash-memory model backed by a byte array. Read, program and erase callbacks check bounds; programming changes bits only from one to zero.

  ```lm3
  include: "../bindings/fs.lm2"
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/storage_extra_littlefs.lm2"

  LittlefsRemount:
      return: int
      run:
          fs\littlefs\lfs_t: filesystem
          fs\littlefs\lfs_file_t: file
          [7]char: output
          Standard\memset(@output[0], 0, 7)
          LittlefsNative\resetMemoryDevice()
          Standard\assert(fs\lfs_format(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
          Standard\assert(fs\lfs_mount(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
          Standard\assert(fs\lfs_file_open(@filesystem, @file, "sample", LittlefsNative\LFS_O_CREAT() | LittlefsNative\LFS_O_WRONLY()) = 0)
          Standard\assert(fs\lfs_file_write(@filesystem, @file, "abc123", 6) = 6)
          Standard\assert(fs\lfs_file_close(@filesystem, @file) = 0 && fs\lfs_unmount(@filesystem) = 0)
          Standard\assert(fs\lfs_mount(@filesystem, LittlefsNative\memoryDeviceConfig()) = 0)
          Standard\assert(fs\lfs_file_open(@filesystem, @file, "sample", LittlefsNative\LFS_O_RDONLY()) = 0)
          Standard\assert(fs\lfs_file_read(@filesystem, @file, @output[0], 6) = 6 && Standard\strcmp(@output[0], "abc123") = 0)
          Standard\assert(fs\lfs_file_close(@filesystem, @file) = 0 && fs\lfs_unmount(@filesystem) = 0)
          Standard\puts("littlefs after remount: abc123")
          return: 0
  ```

  After writing abc123, unmount and remount the filesystem. Reading recovers the same six bytes, confirming persistence in the device model.

  [C99 prototype](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_littlefs_remount.c&lang=en&ref=main#line-1) · [LMX source](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_data_littlefs_remount.lm3&lang=en&ref=main#line-1)

- [`fs\lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L2685)

  Removes a file or directory

  **Call shape [`lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L2685):**

  ```lm2
  fs\littlefs\lfs_remove(input_lfs input_path)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If removing a directory, the directory must be empty.
  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6054)

  Source: [lfs.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-506) · [LMX adapter: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670) · [lfs.h:510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-510) · [LMX adapter: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_7e16810b5cc7fb9c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:510 (littlefs: lfs_remove)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-510) · [LMX adapter: fs.lm2:2670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2670)

- [`fs\lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2729)

  Removes a custom attribute

  **Call shape [`lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2729):**

  ```lm2
  fs\littlefs\lfs_removeattr(input_lfs input_path input_type)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If an attribute is not found, nothing happens.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6134)

  Source: [lfs.h:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-557) · [LMX adapter: fs.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2719) · [lfs.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-562) · [LMX adapter: fs.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2719)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_605604dc0f4d5f20).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:562 (littlefs: lfs_removeattr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-562) · [LMX adapter: fs.lm2:2719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2719)

- [`fs\lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L2699)

  Rename or move a file or directory

  **Call shape [`lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L2699):**

  ```lm2
  fs\littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If the destination exists, it must match the source in type.
  If the destination is a directory, the directory must be empty.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6070)

  Source: [lfs.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-514) · [LMX adapter: fs.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2690) · [lfs.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-520) · [LMX adapter: fs.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2690)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_165f07a9105c62e7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:520 (littlefs: lfs_rename)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-520) · [LMX adapter: fs.lm2:2690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2690)

<a id="purpose-metadata"></a>
## File attributes, permissions and metadata

Metadata describes file size, type, permissions and timestamps. Locks control shared access, while buffer information applies to an open handle.

| Arguments | Meaning and use |
| --- | --- |
| `lfs`, `fs`, `thefile`, `file`, `fh`, `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filepath`, `fname`, `name` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `finfo`, `fno`, `meta`, `wanted`, `timeout`, `buffer`, `size`, `info` | File metadata/attributes and requested-field mask; mtime sets modification time, and total/used receives storage capacity/usage. |

- [`fs\GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3751)

  Query the size of a file within a storage container.

  **Result:** true if the file could be queried or false on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3751):**

  ```lm2
  fs\sdl\GetStorageFileSize(input_storage input_path input_length)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  since: This function is available since SDL 3.2.0.

  sa: SDL_ReadStorageFile
  sa: SDL_StorageReady

  </details>

  **C implementation:** [SDL_storage.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-227)

  Source: [SDL_storage.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-467) · [LMX adapter: fs.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3740) · [SDL_storage.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_storage.h&lang=en#line-481) · [LMX adapter: fs.lm2:3740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3740)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12abf134a1feb7ab).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetStorageFileSize](https://wiki.libsdl.org/SDL3/SDL_GetStorageFileSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4226)

  Gets file status by filehandle

  **Call shape [`SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4226):**

  ```lm2
  fs\spiffs\SPIFFS_fstat(input_fs input_fh input_s)
  ```

  **C implementation:** [spiffs_hydrogen.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-817)

  Source: [spiffs.h:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-516) · [LMX adapter: fs.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4216) · [spiffs.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-522) · [LMX adapter: fs.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4216)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5234e69ce0b9efd2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:522 (spiffs: SPIFFS_fstat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-522) · [LMX adapter: fs.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4216)

- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4159)

  Updates file's metadata

  **Call shape [`SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4159):**

  ```lm2
  fs\spiffs\SPIFFS_fupdate_meta(input_fs input_fh input_meta)
  ```

  **C implementation:** [spiffs_hydrogen.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1011)

  Source: [spiffs.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-555) · [LMX adapter: fs.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4149) · [spiffs.h:561](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-561) · [LMX adapter: fs.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4149)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_460b0907e5239997).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:561 (spiffs: SPIFFS_fupdate_meta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-561) · [LMX adapter: fs.lm2:4149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4149)

- [`fs\SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4077)

  Returns number of total bytes available and number of used bytes. This is an estimation, and depends on if there a many files with little data or few files with much data. NB: If used number of bytes exceeds total bytes, a SPIFFS_check should run. This indicates a power loss in midst of things. In worst case (repeated powerlosses in mending or gc) you might have to delete some files.

  **Call shape [`SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4077):**

  ```lm2
  fs\spiffs\SPIFFS_info(input_fs input_total input_used)
  ```

  **C implementation:** [spiffs_hydrogen.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1174)

  Source: [spiffs.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-607) · [LMX adapter: fs.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4065) · [spiffs.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-619) · [LMX adapter: fs.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4065)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_2736da3112d6b159).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:619 (spiffs: SPIFFS_info)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-619) · [LMX adapter: fs.lm2:4065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4065)

- [`fs\SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L3979)

  Gets file status by path

  **Call shape [`SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L3979):**

  ```lm2
  fs\spiffs\SPIFFS_stat(input_fs input_path input_s)
  ```

  **C implementation:** [spiffs_hydrogen.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-795)

  Source: [spiffs.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-508) · [LMX adapter: fs.lm2:3969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3969) · [spiffs.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-514) · [LMX adapter: fs.lm2:3969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3969)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_3e398e7ee15d5ca2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:514 (spiffs: SPIFFS_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-514) · [LMX adapter: fs.lm2:3969](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3969)

- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L3947)

  Updates file's metadata

  **Call shape [`SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L3947):**

  ```lm2
  fs\spiffs\SPIFFS_update_meta(input_fs input_name input_meta)
  ```

  **C implementation:** [spiffs_hydrogen.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-971)

  Source: [spiffs.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-547) · [LMX adapter: fs.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3937) · [spiffs.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-553) · [LMX adapter: fs.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3937)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_ecabda1cb65f9601).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:553 (spiffs: SPIFFS_update_meta)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-553) · [LMX adapter: fs.lm2:3937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3937)

- [`fs\file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L1100)

  Get the size of any buffer for the specified apr file handle

  **Call shape [`apr_file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L1100):**

  ```lm2
  fs\apr\file_buffer_size_get(input_thefile)
  ```

  **C implementation — source variants:** [os2/buffer.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fbuffer.c&lang=en#line-56) · [unix/buffer.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fbuffer.c&lang=en#line-57) · [win32/buffer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fbuffer.c&lang=en#line-62)

  Source: [apr_file_io.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-670) · [LMX adapter: fs.lm2:1094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1094) · [apr_file_io.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-674) · [LMX adapter: fs.lm2:1094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1094)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2e8365ad0dce8f9f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L697)

  get the specified file's stats.

  **Call shape [`apr_file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L697):**

  ```lm2
  fs\apr\file_info_get(input_finfo input_wanted input_thefile)
  ```

  **C implementation — source variants:** [netware/filestat.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-107) · [os2/filestat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-89) · [unix/filestat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-151) · [win32/filestat.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-486)

  Source: [apr_file_io.h:924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-924) · [LMX adapter: fs.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-687) · [apr_file_io.h:930](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-930) · [LMX adapter: fs.lm2:687](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_52bf3629dbf4a40b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_lock`](../../docs/core_catalog/bindings/fs.lm2#L537)

  Establish a lock on the specified, open file. The lock may be advisory or mandatory, at the discretion of the platform. The lock applies to the file as a whole, rather than a specific range. Locks are established on a per-thread/process basis; a second lock by the same thread will not block.

  **Call shape [`apr_file_lock`](../../docs/core_catalog/bindings/fs.lm2#L537):**

  ```lm2
  fs\apr\file_lock(input_thefile input_type)
  ```

  **C implementation — source variants:** [netware/flock.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fflock.c&lang=en#line-21) · [os2/flock.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fflock.c&lang=en#line-19) · [unix/flock.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fflock.c&lang=en#line-26) · [win32/flock.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fflock.c&lang=en#line-19)

  Source: [apr_file_io.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-789) · [LMX adapter: fs.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-527) · [apr_file_io.h:798](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-798) · [LMX adapter: fs.lm2:527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-527)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a143e04bc1047cbc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L304)

  Set the mtime of the specified file.

  **Call shape [`apr_file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L304):**

  ```lm2
  fs\apr\file_mtime_set(input_fname input_mtime input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  warning: Platforms which do not implement this feature will return
  #APR_ENOTIMPL.

  </details>

  **C implementation — source variants:** [netware/filestat.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-376) · [os2/filestat.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-225) · [unix/filestat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-240) · [win32/filestat.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-868)

  Source: [apr_file_io.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-883) · [LMX adapter: fs.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-294) · [apr_file_io.h:891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-891) · [LMX adapter: fs.lm2:294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-294)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bdefca3781d3a09d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L620)

  Get the timeout value for a pipe or manipulate the blocking state.

  **Call shape [`apr_file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L620):**

  ```lm2
  fs\apr\file_pipe_timeout_get(input_thepipe input_timeout)
  ```

  **C implementation — source variants:** [netware/pipe.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-90) · [os2/pipe.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-197) · [unix/pipe.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-127) · [win32/pipe.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-58)

  Source: [apr_file_io.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-770) · [LMX adapter: fs.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-612) · [apr_file_io.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-775) · [LMX adapter: fs.lm2:612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-612)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12df88ef2f19ba88).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L455)

  Set the timeout value for a pipe or manipulate the blocking state.

  **Call shape [`apr_file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L455):**

  ```lm2
  fs\apr\file_pipe_timeout_set(input_thepipe input_timeout)
  ```

  **C implementation — source variants:** [netware/pipe.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-71) · [os2/pipe.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-174) · [unix/pipe.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-108) · [win32/pipe.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-38)

  Source: [apr_file_io.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-778) · [LMX adapter: fs.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-446) · [apr_file_io.h:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-784) · [LMX adapter: fs.lm2:446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-446)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dab7da466f853bde).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L1128)

  Remove any outstanding locks on the file.

  **Call shape [`apr_file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L1128):**

  ```lm2
  fs\apr\file_unlock(input_thefile)
  ```

  **C implementation — source variants:** [netware/flock.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fflock.c&lang=en#line-33) · [os2/flock.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fflock.c&lang=en#line-30) · [unix/flock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fflock.c&lang=en#line-85) · [win32/flock.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fflock.c&lang=en#line-65)

  Source: [apr_file_io.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-800) · [LMX adapter: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1104) · [apr_file_io.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_io.h&lang=en#line-804) · [LMX adapter: fs.lm2:1104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1104)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bb8e3cd0d573fbdb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\stat`](../../docs/core_catalog/bindings/fs.lm2#L715)

  get the specified file's stats. The file is specified by filename, instead of using a pre-opened file.

  **Call shape [`apr_stat`](../../docs/core_catalog/bindings/fs.lm2#L715):**

  ```lm2
  fs\apr\stat(input_finfo input_fname input_wanted input_pool)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  note: If `APR_INCOMPLETE` is returned all the fields in `finfo` may
  not be filled in, and you need to check the `finfo`->valid bitmask
  to verify that what you're looking for is there.

  </details>

  **C implementation — source variants:** [netware/filestat.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-313) · [os2/filestat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-134) · [unix/filestat.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-284) · [win32/filestat.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-573)

  Source: [apr_file_info.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-215) · [LMX adapter: fs.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-702) · [apr_file_info.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Finclude%2Fapr_file_info.h&lang=en#line-229) · [LMX adapter: fs.lm2:702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-702)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87070d34a5343c60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1790)

  Change attribute of a file/dir

  **Call shape [`f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1790):**

  ```lm2
  fs\fatfs\f_chmod(input_path input_attr input_mask)
  ```

  **C implementation:** [ff.c:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5390)

  Source: [ff.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-339) · [LMX adapter: fs.lm2:1781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1781) · [ff.c:5392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5392)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_cede3b1efc930057).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1831)

  Get file status

  **Call shape [`f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1831):**

  ```lm2
  fs\fatfs\f_stat(input_path input_fno)
  ```

  **C implementation:** [ff.c:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4907)

  Source: [ff.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-338) · [LMX adapter: fs.lm2:1823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1823) · [ff.c:4909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4909)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_04909a77c6946780).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1859)

  Change timestamp of a file/dir

  **Call shape [`f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1859):**

  ```lm2
  fs\fatfs\f_utime(input_path input_fno)
  ```

  **C implementation:** [ff.c:5439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5439)

  Source: [ff.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-340) · [LMX adapter: fs.lm2:1851](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1851) · [ff.c:5441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5441)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_423a51211db1ed86).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2104)

  Should these have different na,es as they do not take in a gbFile * ???

  **Call shape [`gb_file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2104):**

  ```lm2
  fs\gb\file_exists(input_filepath)
  ```

  **Implementation in header — source variants:** [gb.h:7853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7853) · [LMX adapter: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098) · [gb.h:7901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7901) · [LMX adapter: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098)

  Source: [gb.h:2056](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2056) · [LMX adapter: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098) · [gb.h:2057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2057) · [LMX adapter: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3a32827dc94ed59b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2057 (gb: gb_file_exists)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2057) · [LMX adapter: fs.lm2:2098](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2098)

- [`fs\file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2113)

  **Call shape [`gb_file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2113):**

  ```lm2
  fs\gb\file_last_write_time(input_filepath)
  ```

  **Implementation in header — source variants:** [gb.h:7909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7909) · [LMX adapter: fs.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2108) · [gb.h:7986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7986) · [LMX adapter: fs.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2108)

  Source: [gb.h:2058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2058) · [LMX adapter: fs.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2108)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b14ce91ae27718ea).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2058 (gb: gb_file_last_write_time)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2058) · [LMX adapter: fs.lm2:2108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2108)

- [`fs\file_size`](../../docs/core_catalog/bindings/fs.lm2#L2502)

  **Call shape [`gb_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2502):**

  ```lm2
  fs\gb\file_size(input_file)
  ```

  **Implementation in header — source variants:** [gb.h:7835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7835) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492) · [gb.h:7885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7885) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

  Source: [gb.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2037) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a7fae2b54f384058).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [C source: gb.h:2037 (gb: gb_file_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-2037) · [LMX adapter: fs.lm2:2492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2492)

- [`fs\get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1886)

  RTC function (provided by user)

  **Call shape [`get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1886):**

  ```lm2
  fs\fatfs\get_fattime()
  ```

  Source: [ff.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-376) · [LMX adapter: fs.lm2:1880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1880) · [ff.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-378) · [LMX adapter: fs.lm2:1880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1880)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_6ece739b2b358b5c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2946)

  Return the size of the file

  **Call shape [`lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2946):**

  ```lm2
  fs\littlefs\lfs_file_size(input_lfs input_file)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Similar to lfs_file_seek(lfs, file, 0, LFS_SEEK_END)
  Returns the size of the file, or a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6319)

  Source: [lfs.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-654) · [LMX adapter: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938) · [lfs.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-658) · [LMX adapter: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_184f71b945ba3346).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:658 (littlefs: lfs_file_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-658) · [LMX adapter: fs.lm2:2938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2938)

- [`fs\lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L3127)

  Finds the current size of the filesystem

  **Call shape [`lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L3127):**

  ```lm2
  fs\littlefs\lfs_fs_size(input_lfs)
  ```

  <a id="worked-capi_2b2c64b0a60be730"></a>
  **LMX example · `lfs_fs_size`**

  Collect the inputs of `lfs_fs_size` in one method description.

  ```lm2
  ReadLfsFsSize:
      @fs\littlefs\lfs_t: lfs
      return: fs\littlefs\lfs_ssize_t
      run:
          return: fs\littlefs\lfs_fs_size(lfs)
  ```

  Calling `run` yields a `lfs_ssize_t` value that another method of the same input type can receive.

  <details>
  <summary>Details from the library documentation</summary>

  Note: Result is best effort. If files share COW structures, the returned
  size may be larger than the filesystem actually is.

  Returns the number of allocated blocks, or a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6451)

  Source: [lfs.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-719) · [LMX adapter: fs.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3121) · [lfs.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-725) · [LMX adapter: fs.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3121)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_2b2c64b0a60be730).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:725 (littlefs: lfs_fs_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-725) · [LMX adapter: fs.lm2:3121](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3121)

- [`fs\lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3069)

  Filesystem-level filesystem operations

  **Call shape [`lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3069):**

  ```lm2
  fs\littlefs\lfs_fs_stat(input_lfs input_fsinfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Find on-disk info about the filesystem

  Fills out the fsinfo structure based on the filesystem found on-disk.
  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6437)

  Source: [lfs.h:711](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-711) · [LMX adapter: fs.lm2:3061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3061) · [lfs.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-717) · [LMX adapter: fs.lm2:3061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3061)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d3841decb195e8a7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:717 (littlefs: lfs_fs_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-717) · [LMX adapter: fs.lm2:3061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3061)

- [`fs\lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2767)

  Get a custom attribute

  **Call shape [`lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2767):**

  ```lm2
  fs\littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Custom attributes are uniquely identified by an 8-bit type and limited
  to LFS_ATTR_MAX bytes. When read, if the stored attribute is smaller than
  the buffer, it will be padded with zeros. If the stored attribute is larger,
  then it will be silently truncated. If no attribute is found, the error
  LFS_ERR_NOATTR is returned and the buffer is filled with zeros.

  Returns the size of the attribute, or a negative error code on failure.
  Note, the returned size is the size of the attribute on disk, irrespective
  of the size of the buffer. This can be used to dynamically allocate a buffer
  or check for existence.

  </details>

  **C implementation:** [lfs.c:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6099)

  Source: [lfs.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-529) · [LMX adapter: fs.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2753) · [lfs.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-541) · [LMX adapter: fs.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2753)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_980354c31342d150).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:541 (littlefs: lfs_getattr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-541) · [LMX adapter: fs.lm2:2753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2753)

- [`fs\lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2748)

  Set custom attributes

  **Call shape [`lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2748):**

  ```lm2
  fs\littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Custom attributes are uniquely identified by an 8-bit type and limited
  to LFS_ATTR_MAX bytes. If an attribute is not found, it will be
  implicitly created.

  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6116)

  Source: [lfs.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-545) · [LMX adapter: fs.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2734) · [lfs.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-552) · [LMX adapter: fs.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2734)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_9c2b2494b2cf7a90).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:552 (littlefs: lfs_setattr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-552) · [LMX adapter: fs.lm2:2734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2734)

- [`fs\lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L2714)

  Find info about a file or directory

  **Call shape [`lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L2714):**

  ```lm2
  fs\littlefs\lfs_stat(input_lfs input_path input_info)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Fills out the info structure, based on the specified file or directory.
  Returns a negative error code on failure.

  </details>

  **C implementation:** [lfs.c:6085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6085)

  Source: [lfs.h:523](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-523) · [LMX adapter: fs.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2704) · [lfs.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-527) · [LMX adapter: fs.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2704)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_627816752992aa9c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs.h:527 (littlefs: lfs_stat)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.h&lang=en#line-527) · [LMX adapter: fs.lm2:2704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-2704)

<a id="purpose-support"></a>
## Buffers, memory and conversions

Helpers size descriptor and cache memory, map indexes to bytes and inspect errors. Buffer capacity and processed byte count remain separate values.

| Arguments | Meaning and use |
| --- | --- |
| `fs`, `fh` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `a`, `b`, `cp`, `uni`, `alignment`, `size`, `oem`, `num_pages` | Support-memory size/alignment, page map and byte range, or a code-page character to convert. CRC takes bytes and prior checksum state. |

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4366)

  Returns number of bytes needed for the cache buffer given amount of cache pages.

  **Call shape [`SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4366):**

  ```lm2
  fs\spiffs\SPIFFS_buffer_bytes_for_cache(input_fs input_num_pages)
  ```

  **C implementation:** [spiffs_hydrogen.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-20)

  Source: [spiffs.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-811) · [LMX adapter: fs.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4358) · [spiffs.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-815) · [LMX adapter: fs.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4358)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_987d276ada44983a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:815 (spiffs: SPIFFS_buffer_bytes_for_cache)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-815) · [LMX adapter: fs.lm2:4358](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4358)

- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4354)

  Returns number of bytes needed for the filedescriptor buffer given amount of file descriptors.

  **Call shape [`SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4354):**

  ```lm2
  fs\spiffs\SPIFFS_buffer_bytes_for_filedescs(input_fs input_num_descs)
  ```

  **C implementation:** [spiffs_hydrogen.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-16)

  Source: [spiffs.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-804) · [LMX adapter: fs.lm2:4346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4346) · [spiffs.h:808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-808) · [LMX adapter: fs.lm2:4346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4346)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_cbd45b4bc8c53f12).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:808 (spiffs: SPIFFS_buffer_bytes_for_filedescs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-808) · [LMX adapter: fs.lm2:4346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4346)

- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4327)

  Utility function to get number of spiffs_page_ix entries a map buffer must contain on order to map given amount of file data in bytes. See function SPIFFS_ix_map and SPIFFS_ix_map_entries_to_bytes.

  **Result:** needed number of elements in a spiffs_page_ix array needed to
  map given amount of bytes in a file

  **Call shape [`SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4327):**

  ```lm2
  fs\spiffs\SPIFFS_bytes_to_ix_map_entries(input_fs input_bytes)
  ```

  <a id="worked-capi_faad740fc7c28d8f"></a>
  **LMX example · `SPIFFS_bytes_to_ix_map_entries`**

  A table of 32 page indices is available for a 4,096-byte file region. Check its capacity before filling it.

  ```lm2
  fs\spiffs\u32_t: byteCount := 4096
  fs\spiffs\s32_t: entries := fs\spiffs\SPIFFS_bytes_to_ix_map_entries(volume byteCount)
  int: fits := entries > 0 && entries <= 32
  ```

  The calculation accounts for page size and a possible offset within the first page. If `fits` is 1, the table has enough entries.

  **C implementation:** [spiffs_hydrogen.c:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1416)

  Source: [spiffs.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-770) · [LMX adapter: fs.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4317) · [spiffs.h:779](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-779) · [LMX adapter: fs.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4317)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_faad740fc7c28d8f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:779 (spiffs: SPIFFS_bytes_to_ix_map_entries)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-779) · [LMX adapter: fs.lm2:4317](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4317)

- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4429)

  Clears last error.

  **Call shape [`SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4429):**

  ```lm2
  fs\spiffs\SPIFFS_clearerr(input_fs)
  ```

  **C implementation:** [spiffs_hydrogen.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-179)

  Source: [spiffs.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-570) · [LMX adapter: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4424) · [spiffs.h:574](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-574) · [LMX adapter: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4424)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_cbb5602700c22c54).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:574 (spiffs: SPIFFS_clearerr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-574) · [LMX adapter: fs.lm2:4424](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4424)

- [`fs\SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4398)

  Returns last error of last file operation.

  **Call shape [`SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4398):**

  ```lm2
  fs\spiffs\SPIFFS_errno(input_fs)
  ```

  **C implementation:** [spiffs_hydrogen.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-175)

  Source: [spiffs.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-564) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386) · [spiffs.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-568) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_064dc8b54420982e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:568 (spiffs: SPIFFS_errno)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-568) · [LMX adapter: fs.lm2:4386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4386)

- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4211)

  Maps the first level index lookup to a given memory map. This will make reading big files faster, as the memory map will be used for looking up data pages instead of searching for the indices on the physical medium. When mapping, all affected indicies are found and the information is copied to the array.

  **Call shape [`SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4211):**

  ```lm2
  fs\spiffs\SPIFFS_ix_map(input_fs input_fh input_map input_offset input_len input_map_buf)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Maps the first level index lookup to a given memory map. This will make reading big files faster, as the memory map will be used for looking up data pages instead of searching for the indices on the physical medium. When mapping, all affected indicies are found and the information is copied to the array.

  Whole file or only parts of it may be mapped. The index map will cover file contents from argument offset until and including arguments (offset+len). It is valid to map a longer range than the current file size.

  The map will then be populated when the file grows. On garbage collections and file data page movements, the map array will be automatically updated. Do not tamper with the map array, as this contains the references to the data pages.

  Modifying it from outside will corrupt any future readings using this file descriptor. The map will no longer be used when the file descriptor closed or the file is unmapped. This can be useful to get faster and more deterministic timing when reading large files, or when seeking and reading a lot within a file.

  </details>

  **C implementation:** [spiffs_hydrogen.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1296)

  Source: [spiffs.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-718) · [LMX adapter: fs.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4192) · [spiffs.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-745) · [LMX adapter: fs.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4192)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_e299f66c1cbf6e30).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:745 (spiffs: SPIFFS_ix_map)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-745) · [LMX adapter: fs.lm2:4192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4192)

- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4342)

  Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs_page_ix entries. See function SPIFFS_ix_map and SPIFFS_bytes_to_ix_map_entries.

  **Result:** amount of file data in bytes that can be mapped given a map
  buffer having given amount of spiffs_page_ix entries

  **Call shape [`SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4342):**

  ```lm2
  fs\spiffs\SPIFFS_ix_map_entries_to_bytes(input_fs input_map_page_ix_entries)
  ```

  **C implementation:** [spiffs_hydrogen.c:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1422)

  Source: [spiffs.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-781) · [LMX adapter: fs.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4331) · [spiffs.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-790) · [LMX adapter: fs.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4331)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_fd36db41e0b707f7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:790 (spiffs: SPIFFS_ix_map_entries_to_bytes)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-790) · [LMX adapter: fs.lm2:4331](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4331)

- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4277)

  Moves the offset for the index map given in function SPIFFS_ix_map. Parts or all of the map buffer will repopulated.

  **Call shape [`SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4277):**

  ```lm2
  fs\spiffs\SPIFFS_ix_remap(input_fs input_fh input_offs)
  ```

  **C implementation:** [spiffs_hydrogen.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1353)

  Source: [spiffs.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-761) · [LMX adapter: fs.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4266) · [spiffs.h:768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-768) · [LMX adapter: fs.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4266)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9164d3b0c2a61b3a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:768 (spiffs: SPIFFS_ix_remap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-768) · [LMX adapter: fs.lm2:4266](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4266)

- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4121)

  Unmaps the index lookup from this filehandle. All future readings will proceed as normal, requiring reading of the first level indices from physical media. The map and map buffer given in function SPIFFS_ix_map will no longer be referenced by spiffs. It is not strictly necessary to unmap a file before closing it, as closing a file will automatically unmap it.

  **Call shape [`SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4121):**

  ```lm2
  fs\spiffs\SPIFFS_ix_unmap(input_fs input_fh)
  ```

  **C implementation:** [spiffs_hydrogen.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1330)

  Source: [spiffs.h:748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-748) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082) · [spiffs.h:759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-759) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_0a84ba82c555a96d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: spiffs.h:759 (spiffs: SPIFFS_ix_unmap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs.h&lang=en#line-759) · [LMX adapter: fs.lm2:4082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-4082)

- [`fs\ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1457)

  Allocate memory block

  **Call shape [`ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1457):**

  ```lm2
  fs\fatfs\ff_memalloc(input_msize)
  ```

  **C implementation:** [ffsystem.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-17)

  Source: [ff.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-394) · [LMX adapter: fs.lm2:1451](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1451) · [ffsystem.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-18)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_16f5f86e9828ccbc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1896)

  Free memory block

  **Call shape [`ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1896):**

  ```lm2
  fs\fatfs\ff_memfree(input_mblock)
  ```

  **C implementation:** [ffsystem.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-25)

  Source: [ff.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-395) · [LMX adapter: fs.lm2:1891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1891) · [ffsystem.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-26)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_db041e9eb754e70b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1515)

  Create a sync object

  **Call shape [`ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1515):**

  ```lm2
  fs\fatfs\ff_mutex_create(input_vol)
  ```

  **C implementation:** [ffsystem.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-79)

  Source: [ff.h:398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-398) · [LMX adapter: fs.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1509) · [ffsystem.c:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-80)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_70763e2c8a569165).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1530)

  Delete a sync object

  **Call shape [`ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1530):**

  ```lm2
  fs\fatfs\ff_mutex_delete(input_vol)
  ```

  **C implementation:** [ffsystem.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-120)

  Source: [ff.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-399) · [LMX adapter: fs.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1525) · [ffsystem.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_20112cada1e07768).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1536)

  Unlock sync object

  **Call shape [`ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1536):**

  ```lm2
  fs\fatfs\ff_mutex_give(input_vol)
  ```

  **C implementation:** [ffsystem.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-185)

  Source: [ff.h:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-401) · [LMX adapter: fs.lm2:1525](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1525) · [ffsystem.c:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-186)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_c9bc79d5ae9498a9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1521)

  Lock sync object

  **Call shape [`ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1521):**

  ```lm2
  fs\fatfs\ff_mutex_take(input_vol)
  ```

  **C implementation:** [ffsystem.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-152)

  Source: [ff.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-400) · [LMX adapter: fs.lm2:1509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1509) · [ffsystem.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-153)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_399423854342c596).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1590)

  LFN support functions (defined in ffunicode.c)

  **Call shape [`ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1590):**

  ```lm2
  fs\fatfs\ff_oem2uni(input_oem input_cp)
  ```

  **C implementation:** [ffunicode.c:10758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10758)

  Source: [ff.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-382) · [LMX adapter: fs.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1582) · [ff.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-385) · [LMX adapter: fs.lm2:1582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1582)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_a0eb8380a2094c06).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1564)

  Unicode to OEM code conversion

  **Call shape [`ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1564):**

  ```lm2
  fs\fatfs\ff_uni2oem(input_uni input_cp)
  ```

  **C implementation:** [ffunicode.c:10735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10735)

  Source: [ff.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-386) · [LMX adapter: fs.lm2:1556](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1556) · [ffunicode.c:10737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10737)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_97db878b74e3c424).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1338)

  Unicode upper-case conversion

  **Call shape [`ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1338):**

  ```lm2
  fs\fatfs\ff_wtoupper(input_uni)
  ```

  **C implementation:** [ffunicode.c:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10780)

  Source: [ff.h:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.h&lang=en#line-387) · [LMX adapter: fs.lm2:1332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-1332) · [ffunicode.c:10781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10781)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_234f37c346faef77).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3242)

  Align to nearest multiple of a size

  **Call shape [`lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3242):**

  ```lm2
  fs\littlefs\lfs_aligndown(input_a input_alignment)
  ```

  **Implementation in header:** [lfs_util.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-135) · [LMX adapter: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

  Source: [lfs_util.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-134) · [LMX adapter: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235) · [lfs_util.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-135) · [LMX adapter: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_c67498f5d593b974).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:135 (littlefs: lfs_aligndown)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-135) · [LMX adapter: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

- [`fs\lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3248)

  **Call shape [`lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3248):**

  ```lm2
  fs\littlefs\lfs_alignup(input_a input_alignment)
  ```

  **Implementation in header:** [lfs_util.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-139) · [LMX adapter: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

  Source: [lfs_util.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-139) · [LMX adapter: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_736ce293ff8efd3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:139 (littlefs: lfs_alignup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-139) · [LMX adapter: fs.lm2:3235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3235)

- [`fs\lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L3084)

  Software CRC implementation with small lookup table

  **Call shape [`lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L3084):**

  ```lm2
  fs\littlefs\lfs_crc(input_crc input_buffer input_size)
  ```

  **C implementation:** [lfs_util.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=en#line-17)

  **Implementation in header:** [lfs_util.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-234) · [LMX adapter: fs.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3074)

  Source: [lfs_util.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=en#line-16) · [lfs_util.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-238) · [LMX adapter: fs.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3074)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_f288d7d026fe4d39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:238 (littlefs: lfs_crc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-238) · [LMX adapter: fs.lm2:3074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3074)

- [`fs\lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3197)

  Count the number of trailing binary zeros in a lfs_ctz(0) may be undefined

  **Call shape [`lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3197):**

  ```lm2
  fs\littlefs\lfs_ctz(input_a)
  ```

  **Implementation in header:** [lfs_util.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-161) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  Source: [lfs_util.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-159) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-161) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_2d0092af553b87ec).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:161 (littlefs: lfs_ctz)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-161) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

- [`fs\lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3094)

  Deallocate memory, only used if buffers are not provided to littlefs

  **Call shape [`lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3094):**

  ```lm2
  fs\littlefs\lfs_free(input_p)
  ```

  **Implementation in header:** [lfs_util.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-257) · [LMX adapter: fs.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089)

  Source: [lfs_util.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-256) · [LMX adapter: fs.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089) · [lfs_util.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-257) · [LMX adapter: fs.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_9cca701c6004bf99).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:257 (littlefs: lfs_free)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-257) · [LMX adapter: fs.lm2:3089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3089)

- [`fs\lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3203)

  Convert between 32-bit big-endian and native order

  **Call shape [`lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3203):**

  ```lm2
  fs\littlefs\lfs_frombe32(input_a)
  ```

  **Implementation in header:** [lfs_util.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-210) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  Source: [lfs_util.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-209) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-210) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_bd152e8b78fa2fcd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:210 (littlefs: lfs_frombe32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-210) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

- [`fs\lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3209)

  Convert between 32-bit little-endian and native order

  **Call shape [`lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3209):**

  ```lm2
  fs\littlefs\lfs_fromle32(input_a)
  ```

  **Implementation in header:** [lfs_util.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-187) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  Source: [lfs_util.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-186) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-187) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_58291d026c5bef02).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:187 (littlefs: lfs_fromle32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-187) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

- [`fs\lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3138)

  Allocate memory, only used if buffers are not provided to littlefs

  **Call shape [`lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3138):**

  ```lm2
  fs\littlefs\lfs_malloc(input_size)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  littlefs current has no alignment requirements, as it only allocates
  byte-level buffers.

  </details>

  **Implementation in header:** [lfs_util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-245) · [LMX adapter: fs.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132)

  Source: [lfs_util.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-241) · [LMX adapter: fs.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132) · [lfs_util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-245) · [LMX adapter: fs.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_e625f27624dd60c8).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:245 (littlefs: lfs_malloc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-245) · [LMX adapter: fs.lm2:3132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3132)

- [`fs\lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3260)

  Builtin functions, these may be replaced by more efficient toolchain-specific implementations. LFS_NO_INTRINSICS falls back to a more expensive basic C implementation for debugging purposes

  **Call shape [`lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3260):**

  ```lm2
  fs\littlefs\lfs_max(input_a input_b)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Min/max functions for unsigned 32-bit numbers

  </details>

  **Implementation in header:** [lfs_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-126) · [LMX adapter: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

  Source: [lfs_util.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-121) · [LMX adapter: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252) · [lfs_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-126) · [LMX adapter: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_685b4aac2078dfa0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:126 (littlefs: lfs_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-126) · [LMX adapter: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

- [`fs\lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3266)

  **Call shape [`lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3266):**

  ```lm2
  fs\littlefs\lfs_min(input_a input_b)
  ```

  **Implementation in header:** [lfs_util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-130) · [LMX adapter: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

  Source: [lfs_util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-130) · [LMX adapter: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_2f4bbe1e1dcf2f49).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:130 (littlefs: lfs_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-130) · [LMX adapter: fs.lm2:3252](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3252)

- [`fs\lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3215)

  Find the smallest power of 2 greater than or equal to a

  **Call shape [`lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3215):**

  ```lm2
  fs\littlefs\lfs_npw2(input_a)
  ```

  **Implementation in header:** [lfs_util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-144) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  Source: [lfs_util.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-143) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-144) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_3476f2a76bf94a23).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:144 (littlefs: lfs_npw2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-144) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

- [`fs\lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3221)

  Count the number of binary ones in a

  **Call shape [`lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3221):**

  ```lm2
  fs\littlefs\lfs_popc(input_a)
  ```

  **Implementation in header:** [lfs_util.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-170) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  Source: [lfs_util.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-169) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191) · [lfs_util.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-170) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_809c15c037b7bbfc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:170 (littlefs: lfs_popc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-170) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

- [`fs\lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3277)

  Find the sequence comparison of a and b, this is the distance between a and b ignoring overflow

  **Call shape [`lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3277):**

  ```lm2
  fs\littlefs\lfs_scmp(input_a input_b)
  ```

  **Implementation in header:** [lfs_util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-182) · [LMX adapter: fs.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270)

  Source: [lfs_util.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-180) · [LMX adapter: fs.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270) · [lfs_util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-182) · [LMX adapter: fs.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_6e6913024e7ed885).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:182 (littlefs: lfs_scmp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-182) · [LMX adapter: fs.lm2:3270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3270)

- [`fs\lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3226)

  **Call shape [`lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3226):**

  ```lm2
  fs\littlefs\lfs_tobe32(input_a)
  ```

  **Implementation in header:** [lfs_util.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-228) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  Source: [lfs_util.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-228) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_c2e9f788e7390168).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:228 (littlefs: lfs_tobe32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-228) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

- [`fs\lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3231)

  **Call shape [`lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3231):**

  ```lm2
  fs\littlefs\lfs_tole32(input_a)
  ```

  **Implementation in header:** [lfs_util.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-205) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  Source: [lfs_util.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-205) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_df9ba43deda98c35).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [C source: lfs_util.h:205 (littlefs: lfs_tole32)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-205) · [LMX adapter: fs.lm2:3191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Ffs.lm2&lang=en#line-3191)

<a id="example-capi_f288d7d026fe4d39"></a>
### LMX example · `lfs_crc`

Start the littlefs CRC with all 32 bits set. Process the nine ASCII bytes `123456789`.

```lm2
CrcState:
    const: @: bytes
    return: uint32_t
    run:
        uint32_t: initial := 0xFFFFFFFF
        size_t: count := 9
        return: fs\littlefs\lfs_crc(initial bytes count)
```

The accumulator is 873187033. No final inversion is applied, so it can be passed directly to the next update.

[`lfs_crc`](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_f288d7d026fe4d39) · [Reference inputs](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2#L66) · [Call check](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2#L82)

**Practical examples**

- [Keep a littlefs file across remounting](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#scenario-more_data_littlefs_remount)
