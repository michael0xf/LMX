# Files and directories

Files and directories — the Apache APR, FatFs, gb, littlefs, SDL 3 and SPIFFS libraries.

[All operator groups](../operators.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `fs`.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| gb | [Help](../../docs/core_catalog/bindings/bundles_extra_gb.help.lm2) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L2044) | Memory, strings, containers, files and system services. |
| Apache APR | [Help](../../docs/core_catalog/bindings/platform_extra_apr.help.lm2) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L9) | Portable files and directories, buffering, locking and metadata. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L3305) | Platform directories and file access through the storage interface. |
| FatFs | [Help](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L1243) | FAT filesystem implementation over an application-supplied block-device interface. |
| littlefs | [Help](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L2538) | A small power-loss-resilient filesystem whose metadata uses an incremental CRC helper. |
| SPIFFS | [Help](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2) | [Adapters](../../docs/core_catalog/bindings/fs.lm2#L3822) | A small flash filesystem with application-owned flash callbacks and file descriptors. |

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

- [`fs\GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3748)

  Queries the remaining space in a storage container.

  **Result:** the amount of remaining space, in bytes.

  **Call shape [`SDL_GetStorageSpaceRemaining`](../../docs/core_catalog/bindings/fs.lm2#L3748):**

  ```lm2
  fs\sdl\GetStorageSpaceRemaining(input_storage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-412)

  Source: [SDL_storage.h:627](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L627) · [SDL_storage.h:638](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L638)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d9830a7767881e7f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetStorageSpaceRemaining](https://wiki.libsdl.org/SDL3/SDL_GetStorageSpaceRemaining) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4325)

  Runs a consistency check on given filesystem.

  **Call shape [`SPIFFS_check`](../../docs/core_catalog/bindings/fs.lm2#L4325):**

  ```lm2
  fs\spiffs\SPIFFS_check(input_fs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1147)

  Source: [spiffs.h:601](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L601) · [spiffs.h:605](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L605)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_031d6b881f475947).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_check](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L605)

- [`fs\SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4337)

  Formats the entire file system. All data will be lost. The filesystem must not be mounted when calling this.

  **Call shape [`SPIFFS_format`](../../docs/core_catalog/bindings/fs.lm2#L4337):**

  ```lm2
  fs\spiffs\SPIFFS_format(input_fs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-30)

  Source: [spiffs.h:621](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L621) · [spiffs.h:634](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L634)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_dca7746b18558b3d).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_format](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L634)

- [`fs\SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4314)

  Will try to make room for given amount of bytes in the filesystem by moving pages and erasing blocks. If it is physically impossible, err_no will be set to SPIFFS_ERR_FULL. If there already is this amount (or more) of free space, SPIFFS_gc will silently return. It is recommended to call SPIFFS_info before invoking this method in order to determine what amount of bytes to give.

  **Call shape [`SPIFFS_gc`](../../docs/core_catalog/bindings/fs.lm2#L4314):**

  ```lm2
  fs\spiffs\SPIFFS_gc(input_fs input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1219)

  Source: [spiffs.h:667](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L667) · [spiffs.h:684](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L684)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_0174057ca7a93fa8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_gc](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L684)

- [`fs\SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4245)

  Tries to find a block where most or all pages are deleted, and erase that block if found. Does not care for wear levelling. Will not move pages around. If parameter max_free_pages are set to 0, only blocks with only deleted pages will be selected.

  **Call shape [`SPIFFS_gc_quick`](../../docs/core_catalog/bindings/fs.lm2#L4245):**

  ```lm2
  fs\spiffs\SPIFFS_gc_quick(input_fs input_max_free_pages)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1199)

  Source: [spiffs.h:642](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L642) · [spiffs.h:665](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L665)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5c1f460d045df2e3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_gc_quick](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L665)

- [`fs\SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L3970)

  Initializes the file system dynamic parameters and mounts the filesystem. If SPIFFS_USE_MAGIC is enabled the mounting may fail with SPIFFS_ERR_NOT_A_FS if the flash does not contain a recognizable file system. In this case, SPIFFS_format must be called prior to remounting.

  **Call shape [`SPIFFS_mount`](../../docs/core_catalog/bindings/fs.lm2#L3970):**

  ```lm2
  fs\spiffs\SPIFFS_mount(input_fs input_config input_work input_fd_space input_fd_space_size input_cache input_cache_size input_check_cb_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-71)

  Source: [spiffs.h:376](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L376) · [spiffs.h:391](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L391)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_ba9e4ef8efb9bb83).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_mount](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L391)

- [`fs\SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4353)

  Returns nonzero if spiffs is mounted, or zero if unmounted.

  **Call shape [`SPIFFS_mounted`](../../docs/core_catalog/bindings/fs.lm2#L4353):**

  ```lm2
  fs\spiffs\SPIFFS_mounted(input_fs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-26)

  Source: [spiffs.h:636](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L636) · [spiffs.h:640](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L640)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9f858b4a3277e95d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_mounted](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L640)

- [`fs\SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4391)

  Special function. This takes a spiffs config struct and returns the number of blocks this file system was formatted with. This function relies on that following info is set correctly in given config struct:

  **Call shape [`SPIFFS_probe_fs`](../../docs/core_catalog/bindings/fs.lm2#L4391):**

  ```lm2
  fs\spiffs\SPIFFS_probe_fs(input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-63)

  Source: [spiffs.h:343](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L343) · [spiffs.h:373](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L373)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_d2d4d784d9a22385).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_probe_fs](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L373)

- [`fs\SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4368)

  Unmounts the file system. All file handles will be flushed of any cached writes and closed.

  **Call shape [`SPIFFS_unmount`](../../docs/core_catalog/bindings/fs.lm2#L4368):**

  ```lm2
  fs\spiffs\SPIFFS_unmount(input_fs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-155)

  Source: [spiffs.h:396](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L396) · [spiffs.h:401](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L401)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_bc3e2686f725ce0d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_unmount](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L401)

- [`fs\SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4343)

  Prints out a visualization of the filesystem.

  **Call shape [`SPIFFS_vis`](../../docs/core_catalog/bindings/fs.lm2#L4343):**

  ```lm2
  fs\spiffs\SPIFFS_vis(input_fs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1430)

  Source: [spiffs.h:796](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L796) · [spiffs.h:800](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L800)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9c3719bb0e0fe071).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_vis](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L800)

- [`fs\disk_initialize`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_294fd1e9db8023cd)

  Prototypes for disk control functions

  **Call form `disk_initialize`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-65)

  Source: [diskio.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L26) · [diskio.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L29)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_294fd1e9db8023cd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_ioctl`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f3e0a702e5211500)

  **Call form `disk_ioctl`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-202)

  Source: [diskio.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L33) · [diskio.c:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f3e0a702e5211500).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_read`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_53c49a3680375bd3)

  **Call form `disk_read`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-103)

  Source: [diskio.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L31) · [diskio.c:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L105)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_53c49a3680375bd3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_status`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0445fa7edc9e5266)

  **Call form `disk_status`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-27)

  Source: [diskio.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L30) · [diskio.c:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L28)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0445fa7edc9e5266).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\disk_write`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_7de8397035465e24)

  **Call form `disk_write`:** application/port-owned hook requires an explicit owner implementation

  **C implementation:** [diskio.c:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fdiskio.c&lang=en#line-153)

  Source: [diskio.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.h#L32) · [diskio.c:155](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/diskio.c#L155)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_7de8397035465e24).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1787)

  Get number of free clusters on the drive

  **Call shape [`f_getfree`](../../docs/core_catalog/bindings/fs.lm2#L1787):**

  ```lm2
  fs\fatfs\f_getfree(input_path input_nclst input_fatfs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4944](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4944)

  Source: [ff.h:344](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L344) · [ff.c:4947](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4947)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_161f538904957afb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1828)

  Get volume label

  **Call shape [`f_getlabel`](../../docs/core_catalog/bindings/fs.lm2#L1828):**

  ```lm2
  fs\fatfs\f_getlabel(input_path input_label input_vsn)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5507)

  Source: [ff.h:345](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L345) · [ff.c:5509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5509)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_eeab82ac7969cd42).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1858)

  Create a FAT volume

  **Call shape [`f_mkfs`](../../docs/core_catalog/bindings/fs.lm2#L1858):**

  ```lm2
  fs\fatfs\f_mkfs(input_path input_opt input_work input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:6048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6048)

  Source: [ff.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L350) · [ff.c:6052](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6052)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_3ba4962843481532).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1635)

  Mount/Unmount a logical drive

  **Call shape [`f_mount`](../../docs/core_catalog/bindings/fs.lm2#L1635):**

  ```lm2
  fs\fatfs\f_mount(input_fs input_path input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:3744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3744)

  Source: [ff.h:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L349) · [ff.c:3745](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3745)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_3d0c9226b48a115f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1923)

  Set volume label

  **Call shape [`f_setlabel`](../../docs/core_catalog/bindings/fs.lm2#L1923):**

  ```lm2
  fs\fatfs\f_setlabel(input_label)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5608](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5608)

  Source: [ff.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L346) · [ff.c:5609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5609)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f44ffb14ab3399f1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2792)

  Format a block device with the littlefs

  **Call shape [`lfs_format`](../../docs/core_catalog/bindings/fs.lm2#L2792):**

  ```lm2
  fs\littlefs\lfs_format(input_lfs input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:5980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-5980)

  Source: [lfs.c:5978](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.c#L5978) · [lfs.h:477](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L477)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d121f19bace7d4eb).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_format](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L484)

- [`fs\lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L3073)

  Attempt any janitorial work

  **Call shape [`lfs_fs_gc`](../../docs/core_catalog/bindings/fs.lm2#L3073):**

  ```lm2
  fs\littlefs\lfs_fs_gc(input_lfs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6497)

  Source: [lfs.h:749](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L749) · [lfs.h:763](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_44fe64437205c7fa).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_gc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L763)

- [`fs\lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2767)

  Grows the filesystem to a new size, updating the superblock with the new block count.

  **Call shape [`lfs_fs_grow`](../../docs/core_catalog/bindings/fs.lm2#L2767):**

  ```lm2
  fs\littlefs\lfs_fs_grow(input_lfs input_block_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6513](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6513)

  Source: [lfs.h:767](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L767) · [lfs.h:777](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_a00f8b023b4041c8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_grow](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L777)

- [`fs\lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L3079)

  Attempt to make the filesystem consistent and ready for writing

  **Call shape [`lfs_fs_mkconsistent`](../../docs/core_catalog/bindings/fs.lm2#L3079):**

  ```lm2
  fs\littlefs\lfs_fs_mkconsistent(input_lfs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6481)

  Source: [lfs.h:737](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L737) · [lfs.h:745](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_a1e4e1d35ef5a281).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_mkconsistent](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L745)

- [`fs\lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2754)

  Traverse through all blocks in use by the filesystem

  **Call shape [`lfs_fs_traverse`](../../docs/core_catalog/bindings/fs.lm2#L2754):**

  ```lm2
  fs\littlefs\lfs_fs_traverse(input_lfs input_cb input_data)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6465)

  Source: [lfs.h:727](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L727) · [lfs.h:734](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d281d61542ee7c6e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_traverse](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L734)

- [`fs\lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2780)

  Attempts to migrate a previous version of littlefs

  **Call shape [`lfs_migrate`](../../docs/core_catalog/bindings/fs.lm2#L2780):**

  ```lm2
  fs\littlefs\lfs_migrate(input_lfs input_cfg)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6529)

  Source: [lfs.h:782](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L782) · [lfs.h:793](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_be348c9b5fab59dc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_migrate](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L793)

- [`fs\lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2799)

  Mounts a littlefs

  **Call shape [`lfs_mount`](../../docs/core_catalog/bindings/fs.lm2#L2799):**

  ```lm2
  fs\littlefs\lfs_mount(input_lfs input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6010)

  Source: [lfs.h:487](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L487) · [lfs.h:495](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_aced235de146b953).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_mount](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L495)

- [`fs\lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L3085)

  Unmounts a littlefs

  **Call shape [`lfs_unmount`](../../docs/core_catalog/bindings/fs.lm2#L3085):**

  ```lm2
  fs\littlefs\lfs_unmount(input_lfs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6039)

  Source: [lfs.h:497](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L497) · [lfs.h:501](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d2935483c91c5e03).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_unmount](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L501)

<a id="purpose-paths"></a>
## Paths and file names

A path locates a file relative to a current directory, root or selected storage. System-path lookup and renaming use the corresponding platform API.

| Arguments | Meaning and use |
| --- | --- |
| `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `newpath`, `oldpath`, `filepath` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `p`, `flags`, `liststr`, `pathelts`, `rootpath`, `addpath`, `org`, `app` | Path components, root and appended part, or organization/application for a system directory. Flags/style controls normalization and path syntax. |

- [`fs\GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3725)

  Get the directory where the application was run from.

  **Result:** an absolute path in UTF-8 encoding to the application data
  directory. NULL will be returned on error or when the platform
  doesn't implement this functionality, call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetBasePath`](../../docs/core_catalog/bindings/fs.lm2#L3725):**

  ```lm2
  fs\sdl\GetBasePath()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_filesystem.c:487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-487)

  Source: [SDL_filesystem.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L57) · [SDL_filesystem.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L101)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_97652b340912f89b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetBasePath](https://wiki.libsdl.org/SDL3/SDL_GetBasePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3541)

  Get information about a filesystem path.

  **Result:** true on success or false if the file doesn't exist, or another
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetPathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3541):**

  ```lm2
  fs\sdl\GetPathInfo(input_path input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-130)

  Source: [SDL_filesystem.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L456) · [SDL_filesystem.h:473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L473)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b36a89da1a90c489).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPathInfo](https://wiki.libsdl.org/SDL3/SDL_GetPathInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3431)

  Get the user-and-app-specific path where files can be written.

  **Result:** a UTF-8 string of the user directory in platform-dependent
  notation. NULL if there's a problem (creating directory failed,
  etc.). This should be freed with SDL_free() when it is no longer
  needed.

  **Call shape [`SDL_GetPrefPath`](../../docs/core_catalog/bindings/fs.lm2#L3431):**

  ```lm2
  fs\sdl\GetPrefPath(input_org input_app)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-522)

  Source: [SDL_filesystem.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L103) · [SDL_filesystem.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L164)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2af244a456a90e8d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetPrefPath](https://wiki.libsdl.org/SDL3/SDL_GetPrefPath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3664)

  Get information about a filesystem path in a storage container.

  **Result:** true on success or false if the file doesn't exist, or another
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetStoragePathInfo`](../../docs/core_catalog/bindings/fs.lm2#L3664):**

  ```lm2
  fs\sdl\GetStoragePathInfo(input_storage input_path input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-387)

  Source: [SDL_storage.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L611) · [SDL_storage.h:625](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L625)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_781a7a4ec93efa1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetStoragePathInfo](https://wiki.libsdl.org/SDL3/SDL_GetStoragePathInfo) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3449)

  Remove a file or an empty directory.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RemovePath`](../../docs/core_catalog/bindings/fs.lm2#L3449):**

  ```lm2
  fs\sdl\RemovePath(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:28](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-28)

  Source: [SDL_filesystem.h:371](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L371) · [SDL_filesystem.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c7b76c5154df8fd7).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemovePath](https://wiki.libsdl.org/SDL3/SDL_RemovePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3563)

  Remove a file or an empty directory in a writable storage container.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RemoveStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3563):**

  ```lm2
  fs\sdl\RemoveStoragePath(input_storage input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-321)

  Source: [SDL_storage.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L567) · [SDL_storage.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2f839314b14c1b49).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RemoveStoragePath](https://wiki.libsdl.org/SDL3/SDL_RemoveStoragePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3417)

  Rename a file or directory.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenamePath`](../../docs/core_catalog/bindings/fs.lm2#L3417):**

  ```lm2
  fs\sdl\RenamePath(input_oldpath input_newpath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-36)

  Source: [SDL_filesystem.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L387) · [SDL_filesystem.h:410](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L410)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_303d15e92f2a2e0d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenamePath](https://wiki.libsdl.org/SDL3/SDL_RenamePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3606)

  Rename a file or directory in a writable storage container.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_RenameStoragePath`](../../docs/core_catalog/bindings/fs.lm2#L3606):**

  ```lm2
  fs\sdl\RenameStoragePath(input_storage input_oldpath input_newpath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-339)

  Source: [SDL_storage.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L581) · [SDL_storage.h:594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L594)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3d60c14348e5b3d3).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_RenameStoragePath](https://wiki.libsdl.org/SDL3/SDL_RenameStoragePath) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L744)

  Determine the encoding used internally by the FilePath functions Use apr_os_locale_encoding() and/or apr_os_default_encoding() to get the name of the path encoding if it's not UTF-8.

  **Call shape [`apr_filepath_encoding`](../../docs/core_catalog/bindings/fs.lm2#L744):**

  ```lm2
  fs\apr\filepath_encoding(input_style input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/filepath.c:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-306) · [win32/filepath.c:993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-993)

  Source: [apr_file_info.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L412) · [apr_file_info.h:419](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L419)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b1a5a55affbcff30).

  **Further reading:** [DevDocs: Byte strings (related C representation)](https://devdocs.io/c/string/byte) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L993)

  Return the default file path (for relative file names)

  **Call shape [`apr_filepath_get`](../../docs/core_catalog/bindings/fs.lm2#L993):**

  ```lm2
  fs\apr\filepath_get(input_path input_flags input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/filesys.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilesys.c&lang=en#line-67) · [os2/filesys.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilesys.c&lang=en#line-109) · [filepath.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-37) · [win32/filesys.c:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilesys.c&lang=en#line-173)

  Source: [apr_file_info.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L386) · [apr_file_info.h:393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L393)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_f433b74409a52857).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L1031)

  Merge a list of search path components into a single search path emtpy strings in the source array are ignored. the path separator in `liststr` is system specific; e.g., ':' on Unix, ';' on Windows, etc.

  **Call shape [`apr_filepath_list_merge`](../../docs/core_catalog/bindings/fs.lm2#L1031):**

  ```lm2
  fs\apr\filepath_list_merge(input_liststr input_pathelts input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/filepath.c:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-299) · [win32/filepath.c:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-985)

  Source: [apr_file_info.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L373) · [apr_file_info.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L382)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ffb64ba2016ab025).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L775)

  Split a search path into separate components empty path components do not become part of `pathelts.` the path separator in `liststr` is system specific; e.g., ':' on Unix, ';' on Windows, etc.

  **Call shape [`apr_filepath_list_split`](../../docs/core_catalog/bindings/fs.lm2#L775):**

  ```lm2
  fs\apr\filepath_list_split(input_pathelts input_liststr input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/filepath.c:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-292) · [win32/filepath.c:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-978)

  Source: [apr_file_info.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L360) · [apr_file_info.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9095b6d45911e65b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L1015)

  Merge additional file path onto the previously processed rootpath if the flag APR_FILEPATH_TRUENAME is given, and the addpath contains wildcard characters ('*', '?') on platforms that don't support such characters within filenames, the paths will be merged, but the result code will be APR_EPATHWILD, and all further segments will not reflect the true filenames including the wildcard and following segments.

  **Call shape [`apr_filepath_merge`](../../docs/core_catalog/bindings/fs.lm2#L1015):**

  ```lm2
  fs\apr\filepath_merge(input_newpath input_rootpath input_addpath input_flags input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/filepath.c:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-81) · [win32/filepath.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-352)

  Source: [apr_file_info.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L341) · [apr_file_info.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L354)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d5706720145d03e1).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L354)

  Extract the rootpath from the given filepath on return, filepath points to the first non-root character in the given filepath. In the simplest example, given a filepath of "/foo", returns the rootpath of "/" and filepath points at "foo". This is far more complex on other platforms, which will canonicalize the root form to a consistant format, given the APR_FILEPATH_TRUENAME flag, and also test for the validity of that root (e.g., that a drive d:/ or network share //machine/foovol/). The function returns APR_ERELATIVE if filepath isn't rooted (an error), APR_EINCOMPLETE if the root path is ambiguous (but potentially legitimate, e.g. "/" on Windows is incomplete because it doesn't specify the drive letter), or APR_EBADPATH if the root is simply invalid. APR_SUCCESS is returned if filepath is an absolute path.

  **Call shape [`apr_filepath_root`](../../docs/core_catalog/bindings/fs.lm2#L354):**

  ```lm2
  fs\apr\filepath_root(input_rootpath input_filepath input_flags input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/filepath.c:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-64) · [win32/filepath.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilepath.c&lang=en#line-40)

  Source: [apr_file_info.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L313) · [apr_file_info.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L336)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fe4c4aa63578b8c6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Path (computing)](https://en.wikipedia.org/wiki/Path_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L406)

  Set the default file path (for relative file names)

  **Call shape [`apr_filepath_set`](../../docs/core_catalog/bindings/fs.lm2#L406):**

  ```lm2
  fs\apr\filepath_set(input_path input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/filesys.c:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilesys.c&lang=en#line-98) · [os2/filesys.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilesys.c&lang=en#line-137) · [filepath.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilepath.c&lang=en#line-56) · [win32/filesys.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilesys.c&lang=en#line-206)

  Source: [apr_file_info.h:396](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L396) · [apr_file_info.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L401)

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

- [`fs\CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3442)

  Create a directory, and any missing parent directories.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3442):**

  ```lm2
  fs\sdl\CreateDirectory(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-58)

  Source: [SDL_filesystem.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L288) · [SDL_filesystem.h:304](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L304)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d6836e2b5b1f093f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateDirectory](https://wiki.libsdl.org/SDL3/SDL_CreateDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3555)

  Create a directory in a writable storage container.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CreateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3555):**

  ```lm2
  fs\sdl\CreateStorageDirectory(input_storage input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-286)

  Source: [SDL_storage.h:524](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L524) · [SDL_storage.h:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_211db76e32ca46d5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CreateStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_CreateStorageDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3476)

  Enumerate a directory through a callback function.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_EnumerateDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3476):**

  ```lm2
  fs\sdl\EnumerateDirectory(input_path input_callback input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-119)

  Source: [SDL_filesystem.h:346](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L346) · [SDL_filesystem.h:369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L369)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_305bc1c363fa4943).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnumerateDirectory](https://wiki.libsdl.org/SDL3/SDL_EnumerateDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3581)

  Enumerate a directory in a storage container through a callback function.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_EnumerateStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3581):**

  ```lm2
  fs\sdl\EnumerateStorageDirectory(input_storage input_path input_callback input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-304)

  Source: [SDL_storage.h:538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L538) · [SDL_storage.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_831715042406bdf8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_EnumerateStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_EnumerateStorageDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3736)

  Get what the system believes is the "current working directory."

  **Result:** a UTF-8 string of the current working directory in
  platform-dependent notation. NULL if there's a problem. This
  should be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetCurrentDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3736):**

  ```lm2
  fs\sdl\GetCurrentDirectory()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  **C implementation:** [SDL_filesystem.c:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-537)

  Source: [SDL_filesystem.h:508](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L508) · [SDL_filesystem.h:529](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c6d6b69233691886).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetCurrentDirectory](https://wiki.libsdl.org/SDL3/SDL_GetCurrentDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3509)

  Enumerate a directory tree, filtered by pattern, and return a list.

  **Result:** an array of strings on success or NULL on failure; call
  SDL_GetError() for more information. This is a single allocation
  that should be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GlobDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3509):**

  ```lm2
  fs\sdl\GlobDirectory(input_path input_pattern input_flags input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-478)

  Source: [SDL_filesystem.h:475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L475) · [SDL_filesystem.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2a7cbea0d7456677).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GlobDirectory](https://wiki.libsdl.org/SDL3/SDL_GlobDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3628)

  Enumerate a directory tree, filtered by pattern, and return a list.

  **Result:** an array of strings on success or NULL on failure; call
  SDL_GetError() for more information. The caller should pass the
  returned pointer to SDL_free when done with it. This is a single
  allocation that should be freed with SDL_free() when it is no
  longer needed.

  **Call shape [`SDL_GlobStorageDirectory`](../../docs/core_catalog/bindings/fs.lm2#L3628):**

  ```lm2
  fs\sdl\GlobStorageDirectory(input_storage input_path input_pattern input_flags input_count)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-434)

  Source: [SDL_storage.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L640) · [SDL_storage.h:678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L678)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4ea66b209feff787).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GlobStorageDirectory](https://wiki.libsdl.org/SDL3/SDL_GlobStorageDirectory) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L3991)

  Opens a file by given dir entry. Optimization purposes, when traversing a file system with SPIFFS_readdir a normal SPIFFS_open would need to traverse the filesystem again to find the file, whilst SPIFFS_open_by_dirent already knows where the file resides.

  **Call shape [`SPIFFS_open_by_dirent`](../../docs/core_catalog/bindings/fs.lm2#L3991):**

  ```lm2
  fs\spiffs\SPIFFS_open_by_dirent(input_fs input_e input_flags input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-290)

  Source: [spiffs.h:422](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L422) · [spiffs.h:435](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L435)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_e73c615f884b2035).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_open_by_dirent](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L435)

- [`fs\dir_close`](../../docs/core_catalog/bindings/fs.lm2#L1042)

  close the specified directory.

  **Call shape [`apr_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L1042):**

  ```lm2
  fs\apr\dir_close(input_thedir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/dir.c:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-54) · [unix/dir.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-109) · [win32/dir.c:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-106)

  Source: [apr_file_info.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L248) · [apr_file_info.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L252)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_520432253d0f410c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_make`](../../docs/core_catalog/bindings/fs.lm2#L262)

  Create a new directory on the file system.

  **Call shape [`apr_dir_make`](../../docs/core_catalog/bindings/fs.lm2#L262):**

  ```lm2
  fs\apr\dir_make(input_path input_perm input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/dir.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-133) · [unix/dir.c:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-297) · [win32/dir.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-289)

  Source: [apr_file_io.h:895](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L895) · [apr_file_io.h:901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L901)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d0740ae945ca9a98).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L271)

  Creates a new directory on the file system, but behaves like 'mkdir -p'. Creates intermediate directories as required. No error will be reported if PATH already exists.

  **Call shape [`apr_dir_make_recursive`](../../docs/core_catalog/bindings/fs.lm2#L271):**

  ```lm2
  fs\apr\dir_make_recursive(input_path input_perm input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [dir_make_recurse.c:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir_make_recurse.c&lang=en#line-63) · [unix/dir.c:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-310) · [win32/dir.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-342)

  Source: [apr_file_io.h:904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L904) · [apr_file_io.h:911](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L911)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9f33f97e584c1b1a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_open`](../../docs/core_catalog/bindings/fs.lm2#L790)

  Open the specified directory.

  **Call shape [`apr_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L790):**

  ```lm2
  fs\apr\dir_open(input_new_dir input_dirname input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/dir.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-32) · [unix/dir.c:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-75) · [win32/dir.c:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-48)

  Source: [apr_file_info.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L238) · [apr_file_info.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L244)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_58d3f8992031c0ae).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_read`](../../docs/core_catalog/bindings/fs.lm2#L668)

  Read the next entry from the specified directory. No ordering is guaranteed for the entries read.

  **Call shape [`apr_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L668):**

  ```lm2
  fs\apr\dir_read(input_finfo input_wanted input_thedir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/dir.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-71) · [unix/dir.c:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-142) · [win32/dir.c:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-112)

  Source: [apr_file_info.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L254) · [apr_file_info.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4ed769e871310094).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L419)

  Remove directory from the file system. Removing a directory which is in-use (e.g., the current working directory, or during apr_dir_read, or with an open file) is not portable.

  **Call shape [`apr_dir_remove`](../../docs/core_catalog/bindings/fs.lm2#L419):**

  ```lm2
  fs\apr\dir_remove(input_path input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/dir.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-140) · [unix/dir.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-343) · [win32/dir.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-381)

  Source: [apr_file_io.h:915](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L915) · [apr_file_io.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L922)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_be557cc404fa2da8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L1048)

  Rewind the directory to the first entry.

  **Call shape [`apr_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L1048):**

  ```lm2
  fs\apr\dir_rewind(input_thedir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/dir.c:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fdir.c&lang=en#line-126) · [unix/dir.c:291](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fdir.c&lang=en#line-291) · [win32/dir.c:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fdir.c&lang=en#line-274)

  Source: [apr_file_info.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L270) · [apr_file_info.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L274)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8e52ae2a98e41d7b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L380)

  Find an existing directory suitable as a temporary storage location.

  **Call shape [`apr_temp_dir_get`](../../docs/core_catalog/bindings/fs.lm2#L380):**

  ```lm2
  fs\apr\temp_dir_get(input_temp_dir input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [tempdir.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ftempdir.c&lang=en#line-40)

  Source: [apr_file_io.h:987](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L987) · [apr_file_io.h:996](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L996)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2fc657f8e04622e5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1945)

  Change current directory

  **Call shape [`f_chdir`](../../docs/core_catalog/bindings/fs.lm2#L1945):**

  ```lm2
  fs\fatfs\f_chdir(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4362)

  Source: [ff.h:341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L341) · [ff.c:4363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4363)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_f577d9c0633b09c8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1951)

  Change current drive

  **Call shape [`f_chdrive`](../../docs/core_catalog/bindings/fs.lm2#L1951):**

  ```lm2
  fs\fatfs\f_chdrive(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4340)

  Source: [ff.h:342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L342) · [ff.c:4341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4341)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_bd2f150a1217df5d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1607)

  Find first file

  **Call shape [`f_findfirst`](../../docs/core_catalog/bindings/fs.lm2#L1607):**

  ```lm2
  fs\fatfs\f_findfirst(input_dp input_fno input_path input_pattern)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4880)

  Source: [ff.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L333) · [ff.c:4881](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4881)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_8ec1ca3dd8b399b6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1583)

  Find next file

  **Call shape [`f_findnext`](../../docs/core_catalog/bindings/fs.lm2#L1583):**

  ```lm2
  fs\fatfs\f_findnext(input_dp input_fno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4855)

  Source: [ff.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L334) · [ff.c:4856](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4856)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_b63876a51434d249).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1957)

  Create a sub directory

  **Call shape [`f_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L1957):**

  ```lm2
  fs\fatfs\f_mkdir(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5181)

  Source: [ff.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L335) · [ff.c:5182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5182)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_749028598b9b9a9c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2812)

  Close a directory

  **Call shape [`lfs_dir_close`](../../docs/core_catalog/bindings/fs.lm2#L2812):**

  ```lm2
  fs\littlefs\lfs_dir_close(input_lfs input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6365)

  Source: [lfs.h:676](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L676) · [lfs.h:680](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_888448bad9b79919).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_close](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L680)

- [`fs\lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L2846)

  Open a directory

  **Call shape [`lfs_dir_open`](../../docs/core_catalog/bindings/fs.lm2#L2846):**

  ```lm2
  fs\littlefs\lfs_dir_open(input_lfs input_dir input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6350)

  Source: [lfs.h:670](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L670) · [lfs.h:674](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d228af52ecc9100b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_open](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L674)

- [`fs\lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2876)

  Read an entry in the directory

  **Call shape [`lfs_dir_read`](../../docs/core_catalog/bindings/fs.lm2#L2876):**

  ```lm2
  fs\littlefs\lfs_dir_read(input_lfs input_dir input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6379)

  Source: [lfs.h:682](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L682) · [lfs.h:687](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_45e9f601871c8e69).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_read](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L687)

- [`fs\lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2819)

  Change the position of the directory to the beginning of the directory

  **Call shape [`lfs_dir_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2819):**

  ```lm2
  fs\littlefs\lfs_dir_rewind(input_lfs input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6423)

  Source: [lfs.h:705](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L705) · [lfs.h:708](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_6ee038a45fe40691).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_rewind](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L708)

- [`fs\lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2861)

  Change the position of the directory

  **Call shape [`lfs_dir_seek`](../../docs/core_catalog/bindings/fs.lm2#L2861):**

  ```lm2
  fs\littlefs\lfs_dir_seek(input_lfs input_dir input_off)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6394)

  Source: [lfs.h:689](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L689) · [lfs.h:695](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_83d833cf91e17ead).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_seek](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L695)

- [`fs\lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2831)

  Return the position of the directory

  **Call shape [`lfs_dir_tell`](../../docs/core_catalog/bindings/fs.lm2#L2831):**

  ```lm2
  fs\littlefs\lfs_dir_tell(input_lfs input_dir)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6409)

  Source: [lfs.h:697](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L697) · [lfs.h:703](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_da313469df66e007).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_dir_tell](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L703)

- [`fs\lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L2649)

  Create a directory

  **Call shape [`lfs_mkdir`](../../docs/core_catalog/bindings/fs.lm2#L2649):**

  ```lm2
  fs\littlefs\lfs_mkdir(input_lfs input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6335)

  Source: [lfs.h:664](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L664) · [lfs.h:667](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_6236ae4923d8b151).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_mkdir](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L667)

<a id="purpose-handles"></a>
## Opening and closing

Opening associates a path and access mode with a handle. Files, directories and storage objects have different types and close operations; finish dependent reads and writes before closing.

### Standard I/O streams and pipes

| Arguments | Meaning and use |
| --- | --- |
| `thefile` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `filename` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `pool`, `in`, `out`, `flags`, `blocking`, `std`, `pool_in`, `pool_out` | Pipe ends, blocking mode and the selected standard stream. Memory pools control APR handle lifetime. |

- [`fs\file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L248)

  Create a named pipe.

  **Call shape [`apr_file_namedpipe_create`](../../docs/core_catalog/bindings/fs.lm2#L248):**

  ```lm2
  fs\apr\file_namedpipe_create(input_filename input_perm input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/pipe.c:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-232) · [os2/pipe.c:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-166) · [unix/pipe.c:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-280) · [win32/pipe.c:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-228)

  Source: [apr_file_io.h:760](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L760) · [apr_file_io.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L766)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_62db23e9835d74ca).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L806)

  open standard error as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Call shape [`apr_file_open_flags_stderr`](../../docs/core_catalog/bindings/fs.lm2#L806):**

  ```lm2
  fs\apr\file_open_flags_stderr(input_thefile input_flags input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-225) · [unix/open.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-333) · [win32/open.c:679](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-679)

  Source: [apr_file_io.h:373](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L373) · [apr_file_io.h:390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L390)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_60246772f8fee89f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L815)

  open standard input as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Call shape [`apr_file_open_flags_stdin`](../../docs/core_catalog/bindings/fs.lm2#L815):**

  ```lm2
  fs\apr\file_open_flags_stdin(input_thefile input_flags input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-245) · [unix/open.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-351) · [win32/open.c:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-717)

  Source: [apr_file_io.h:415](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L415) · [apr_file_io.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5e9c73078a15e3a1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L824)

  open standard output as an apr file pointer, with flags. #APR_FOPEN_EXCL #APR_FOPEN_BUFFERED #APR_FOPEN_XTHREAD #APR_FOPEN_SHARELOCK #APR_FOPEN_SENDFILE_ENABLED #APR_FOPEN_LARGEFILE

  **Call shape [`apr_file_open_flags_stdout`](../../docs/core_catalog/bindings/fs.lm2#L824):**

  ```lm2
  fs\apr\file_open_flags_stdout(input_thefile input_flags input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-235) · [unix/open.c:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-342) · [win32/open.c:698](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-698)

  Source: [apr_file_io.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L394) · [apr_file_io.h:411](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L411)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4690aacf9a0e88a0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L886)

  Open standard error as an apr file pointer. The only reason that the apr_file_open_std* functions exist is that you may not always have a stderr/out/in on Windows. This is generally a problem with newer versions of Windows and services.

  **Call shape [`apr_file_open_stderr`](../../docs/core_catalog/bindings/fs.lm2#L886):**

  ```lm2
  fs\apr\file_open_stderr(input_thefile input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-255) · [unix/open.c:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-360) · [win32/open.c:736](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-736)

  Source: [apr_file_io.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L335) · [apr_file_io.h:350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L350)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_31b5660a33f5ad6b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L893)

  open standard input as an apr file pointer. See remarks for apr_file_open_stderr().

  **Call shape [`apr_file_open_stdin`](../../docs/core_catalog/bindings/fs.lm2#L893):**

  ```lm2
  fs\apr\file_open_stdin(input_thefile input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-267) · [unix/open.c:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-372) · [win32/open.c:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-746)

  Source: [apr_file_io.h:363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L363) · [apr_file_io.h:370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L370)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9ad779bc6b9d0370).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L900)

  open standard output as an apr file pointer. See remarks for apr_file_open_stderr().

  **Call shape [`apr_file_open_stdout`](../../docs/core_catalog/bindings/fs.lm2#L900):**

  ```lm2
  fs\apr\file_open_stdout(input_thefile input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-261) · [unix/open.c:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-366) · [win32/open.c:741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-741)

  Source: [apr_file_io.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L353) · [apr_file_io.h:360](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L360)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_fb0dab6eaaeb4e6c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L978)

  Create an anonymous pipe. By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app.

  **Call shape [`apr_file_pipe_create`](../../docs/core_catalog/bindings/fs.lm2#L978):**

  ```lm2
  fs\apr\file_pipe_create(input_in input_out input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/pipe.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-197) · [os2/pipe.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-127) · [unix/pipe.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-244) · [win32/pipe.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-66)

  Source: [apr_file_io.h:691](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L691) · [apr_file_io.h:704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L704)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7a96ecbcbc374075).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L938)

  Create an anonymous pipe which portably supports async timeout options. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app. Use this function rather than apr_file_pipe_create() to create pipes where one or both ends require non-blocking semantics.

  **Call shape [`apr_file_pipe_create_ex`](../../docs/core_catalog/bindings/fs.lm2#L938):**

  ```lm2
  fs\apr\file_pipe_create_ex(input_in input_out input_blocking input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/pipe.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-202) · [os2/pipe.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-134) · [unix/pipe.c:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-250) · [win32/pipe.c:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-74)

  Source: [apr_file_io.h:708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L708) · [apr_file_io.h:728](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L728)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_cc8a7d22733b4991).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L960)

  Create an anonymous pipe which portably supports async timeout options, placing each side of the pipe in a different pool. #APR_FULL_BLOCK #APR_READ_BLOCK #APR_WRITE_BLOCK #APR_FULL_NONBLOCK By default, the returned file descriptors will be inherited by child processes created using apr_proc_create(). This can be changed using apr_file_inherit_unset(). Some platforms cannot toggle between blocking and nonblocking, and when passing a pipe as a standard handle to an application which does not expect it, a non-blocking stream will fluxor the client app. Use this function rather than apr_file_pipe_create() to create pipes where one or both ends require non-blocking semantics.

  **Call shape [`apr_file_pipe_create_pools`](../../docs/core_catalog/bindings/fs.lm2#L960):**

  ```lm2
  fs\apr\file_pipe_create_pools(input_in input_out input_blocking input_pool_in input_pool_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/pipe.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-218) · [os2/pipe.c:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-149) · [unix/pipe.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-266) · [win32/pipe.c:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-82)

  Source: [apr_file_io.h:733](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L733) · [apr_file_io.h:754](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L754)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0901a5455c854fd6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2182)

  **Call shape [`gb_file_get_standard`](../../docs/core_catalog/bindings/fs.lm2#L2182):**

  ```lm2
  fs\gb\file_get_standard(input_std)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:7823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7823) · [gb.h:7873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7873)

  Source: [gb.h:2020](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a8680cfcf445858e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_get_standard](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2020)

### Storage objects and system directories

| Arguments | Meaning and use |
| --- | --- |
| `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `props`, `iface`, `userdata`, `override`, `org`, `app`, `folder` | SDL storage settings, interface implementation and its userdata. Org/app selects application storage; folder selects a system directory. |

- [`fs\CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3761)

  Closes and frees a storage container.

  **Result:** true if the container was freed with no errors, false otherwise;
  call SDL_GetError() for more information. Even if the function
  returns an error, the container data will be freed; the error is
  only for informational purposes.

  **Call shape [`SDL_CloseStorage`](../../docs/core_catalog/bindings/fs.lm2#L3761):**

  ```lm2
  fs\sdl\CloseStorage(input_storage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-204)

  Source: [SDL_storage.h:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L434) · [SDL_storage.h:450](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L450)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_f851946feb817339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CloseStorage](https://wiki.libsdl.org/SDL3/SDL_CloseStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3335)

  Finds the most suitable user folder for a specific purpose.

  **Result:** either a null-terminated C string containing the full path to the
  folder, or NULL if an error happened.

  **Call shape [`SDL_GetUserFolder`](../../docs/core_catalog/bindings/fs.lm2#L3335):**

  ```lm2
  fs\sdl\GetUserFolder(input_folder)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-498)

  Source: [SDL_filesystem.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L211) · [SDL_filesystem.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L236)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ccbd93bc0c53f339).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetUserFolder](https://wiki.libsdl.org/SDL3/SDL_GetUserFolder) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3460)

  Opens up a container for local filesystem storage.

  **Result:** a filesystem storage container on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenFileStorage`](../../docs/core_catalog/bindings/fs.lm2#L3460):**

  ```lm2
  fs\sdl\OpenFileStorage(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-177)

  Source: [SDL_storage.h:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L381) · [SDL_storage.h:403](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L403)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_56af0fa2cf883a5a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenFileStorage](https://wiki.libsdl.org/SDL3/SDL_OpenFileStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3713)

  Opens up a container using a client-provided storage interface.

  **Result:** a storage container on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenStorage`](../../docs/core_catalog/bindings/fs.lm2#L3713):**

  ```lm2
  fs\sdl\OpenStorage(input_iface input_userdata)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-182)

  Source: [SDL_storage.h:405](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L405) · [SDL_storage.h:432](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L432)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_da91d02b23e15b1f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenStorage](https://wiki.libsdl.org/SDL3/SDL_OpenStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3490)

  Opens up a read-only container for the application's filesystem.

  **Result:** a title storage container on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenTitleStorage`](../../docs/core_catalog/bindings/fs.lm2#L3490):**

  ```lm2
  fs\sdl\OpenTitleStorage(input_override input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-89)

  Source: [SDL_storage.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L334) · [SDL_storage.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L353)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_141aba106bb0a091).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenTitleStorage](https://wiki.libsdl.org/SDL3/SDL_OpenTitleStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3525)

  Opens up a container for a user's unique read/write filesystem.

  **Result:** a user storage container on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_OpenUserStorage`](../../docs/core_catalog/bindings/fs.lm2#L3525):**

  ```lm2
  fs\sdl\OpenUserStorage(input_org input_app input_props)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-133)

  Source: [SDL_storage.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L355) · [SDL_storage.h:379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L379)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c73bd0d00f7320bd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_OpenUserStorage](https://wiki.libsdl.org/SDL3/SDL_OpenUserStorage) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

### Opening, creating, closing and duplicating handles

| Arguments | Meaning and use |
| --- | --- |
| `file`, `fs`, `lfs`, `fp`, `dp`, `fh` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filename`, `fname`, `name` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `mode`, `flags`, `new_file`, `old_file`, `flag`, `perm`, `newf`, `templ` | Open mode/permissions, source/new handles for duplication, a temporary-name template and file-buffer configuration. |

- [`fs\SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4022)

  Closes a filehandle. If there are pending write operations, these are finalized before closing.

  **Call shape [`SPIFFS_close`](../../docs/core_catalog/bindings/fs.lm2#L4022):**

  ```lm2
  fs\spiffs\SPIFFS_close(input_fs input_fh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-894)

  Source: [spiffs.h:531](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L531) · [spiffs.h:536](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L536)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_173f1b6ea97c8787).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_close](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L536)

- [`fs\SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4379)

  Closes a directory stream

  **Call shape [`SPIFFS_closedir`](../../docs/core_catalog/bindings/fs.lm2#L4379):**

  ```lm2
  fs\spiffs\SPIFFS_closedir(input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1140)

  Source: [spiffs.h:587](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L587) · [spiffs.h:591](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L591)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_d1d0605692f34462).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_closedir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L591)

- [`fs\SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L3942)

  Creates a new file.

  **Call shape [`SPIFFS_creat`](../../docs/core_catalog/bindings/fs.lm2#L3942):**

  ```lm2
  fs\spiffs\SPIFFS_creat(input_fs input_path input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-184)

  Source: [spiffs.h:403](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L403) · [spiffs.h:409](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L409)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_3b805087fd28709b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_creat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L409)

- [`fs\SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L3927)

  Opens/creates a file.

  **Call shape [`SPIFFS_open`](../../docs/core_catalog/bindings/fs.lm2#L3927):**

  ```lm2
  fs\spiffs\SPIFFS_open(input_fs input_path input_flags input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-209)

  Source: [spiffs.h:411](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L411) · [spiffs.h:420](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L420)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_7828c9983e54fee1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_open](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L420)

- [`fs\SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4230)

  Opens a file by given page index. Optimization purposes, opens a file by directly pointing to the page index in the spi flash. If the page index does not point to a file header SPIFFS_ERR_NOT_A_FILE is returned.

  **Call shape [`SPIFFS_open_by_page`](../../docs/core_catalog/bindings/fs.lm2#L4230):**

  ```lm2
  fs\spiffs\SPIFFS_open_by_page(input_fs input_page_ix input_flags input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-323)

  Source: [spiffs.h:437](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L437) · [spiffs.h:451](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L451)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_6b5a3d4c7e487728).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_open_by_page](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L451)

- [`fs\SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L3894)

  Opens a directory stream corresponding to the given name. The stream is positioned at the first entry in the directory. On hydrogen builds the name argument is ignored as hydrogen builds always correspond to a flat file structure - no directories.

  **Call shape [`SPIFFS_opendir`](../../docs/core_catalog/bindings/fs.lm2#L3894):**

  ```lm2
  fs\spiffs\SPIFFS_opendir(input_fs input_name input_d)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1045](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1045)

  Source: [spiffs.h:576](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L576) · [spiffs.h:585](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L585)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9455808d5c3552c4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_opendir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L585)

- [`fs\file_close`](../../docs/core_catalog/bindings/fs.lm2#L1070)

  Close the specified file.

  **Call shape [`apr_file_close`](../../docs/core_catalog/bindings/fs.lm2#L1070):**

  ```lm2
  fs\apr\file_close(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-122) · [unix/open.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-253) · [win32/open.c:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-493)

  Source: [apr_file_io.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L254) · [apr_file_io.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L258)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_4fc11637ae78cc36).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_dup`](../../docs/core_catalog/bindings/fs.lm2#L861)

  Duplicate the specified file descriptor. *new_file must point to a valid apr_file_t, or point to NULL.

  **Call shape [`apr_file_dup`](../../docs/core_catalog/bindings/fs.lm2#L861):**

  ```lm2
  fs\apr\file_dup(input_new_file input_old_file input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/filedup.c:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=en#line-66) · [unix/filedup.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=en#line-128) · [win32/filedup.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=en#line-26)

  Source: [apr_file_io.h:617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L617) · [apr_file_io.h:624](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L624)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c0b7800318bdd098).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L593)

  Duplicate the specified file descriptor and close the original new_file MUST point at a valid apr_file_t. It cannot be NULL.

  **Call shape [`apr_file_dup2`](../../docs/core_catalog/bindings/fs.lm2#L593):**

  ```lm2
  fs\apr\file_dup2(input_new_file input_old_file input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/filedup.c:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=en#line-78) · [unix/filedup.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=en#line-134) · [win32/filedup.c:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=en#line-69)

  Source: [apr_file_io.h:628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L628) · [apr_file_io.h:636](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L636)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ec633c45883679ca).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L918)

  Open a temporary file

  **Call shape [`apr_file_mktemp`](../../docs/core_catalog/bindings/fs.lm2#L918):**

  ```lm2
  fs\apr\file_mktemp(input_fp input_templ input_flags input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/mktemp.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fmktemp.c&lang=en#line-26) · [unix/mktemp.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fmktemp.c&lang=en#line-176)

  Source: [apr_file_io.h:966](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L966) · [apr_file_io.h:983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L983)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d52131b97f4ac852).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_open`](../../docs/core_catalog/bindings/fs.lm2#L846)

  Open the specified file. #APR_FOPEN_READ open for reading #APR_FOPEN_WRITE open for writing #APR_FOPEN_CREATE create the file if not there #APR_FOPEN_APPEND file ptr is set to end prior to all writes #APR_FOPEN_TRUNCATE set length to zero if file exists #APR_FOPEN_BINARY not a text file #APR_FOPEN_BUFFERED buffer the data. Default is non-buffered #APR_FOPEN_EXCL return error if #APR_FOPEN_CREATE and file exists #APR_FOPEN_DELONCLOSE delete the file after closing #APR_FOPEN_XTHREAD Platform dependent tag to open the file for use across multiple threads #APR_FOPEN_SHARELOCK Platform dependent support for higher level locked read/write access to support writes across process/machines #APR_FOPEN_NOCLEANUP Do not register a cleanup with the pool passed in on the `pool` argument (see below) #APR_FOPEN_SENDFILE_ENABLED Open with appropriate platform semantics for sendfile operations. Advisory only, apr_socket_sendfile does not check this flag #APR_FOPEN_LARGEFILE Platform dependent flag to enable large file support, see WARNING below #APR_FOPEN_SPARSE Platform dependent flag to enable sparse file support, see WARNING below #APR_FOPEN_NONBLOCK Platform dependent flag to enable non blocking file io If perm is #APR_FPROT_OS_DEFAULT and the file is being created, appropriate default permissions will be used. By default, the returned file descriptor will not be inherited by child processes created by apr_proc_create(). This can be changed using apr_file_inherit_set().

  **Call shape [`apr_file_open`](../../docs/core_catalog/bindings/fs.lm2#L846):**

  ```lm2
  fs\apr\file_open(input_newf input_fname input_flag input_perm input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-33) · [unix/open.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-90) · [win32/open.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-321)

  Source: [apr_file_io.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L212) · [apr_file_io.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L250)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d1827ef6050e00ff).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_close`](../../docs/core_catalog/bindings/fs.lm2#L1900)

  Close an open file object

  **Call shape [`f_close`](../../docs/core_catalog/bindings/fs.lm2#L1900):**

  ```lm2
  fs\fatfs\f_close(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4304)

  Source: [ff.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L324) · [ff.c:4305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4305)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_40d9de916f340e83).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1889)

  Close an open directory

  **Call shape [`f_closedir`](../../docs/core_catalog/bindings/fs.lm2#L1889):**

  ```lm2
  fs\fatfs\f_closedir(input_dp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4786](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4786)

  Source: [ff.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L331) · [ff.c:4787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4787)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_1ba4f53c16859693).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_open`](../../docs/core_catalog/bindings/fs.lm2#L1729)

  Open or create a file

  **Call shape [`f_open`](../../docs/core_catalog/bindings/fs.lm2#L1729):**

  ```lm2
  fs\fatfs\f_open(input_fp input_path input_mode)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:3804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-3804)

  Source: [ff.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L323) · [ff.c:3805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L3805)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_9e5d0e73fde725df).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1620)

  Open a directory

  **Call shape [`f_opendir`](../../docs/core_catalog/bindings/fs.lm2#L1620):**

  ```lm2
  fs\fatfs\f_opendir(input_dp input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4724)

  Source: [ff.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L330) · [ff.c:4725](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4725)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_8f202c6ecdab47c7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_close`](../../docs/core_catalog/bindings/fs.lm2#L2456)

  **Call shape [`gb_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2456):**

  ```lm2
  fs\gb\file_close(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7714)

  Source: [gb.h:2034](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a8d2ef6134158117).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_close](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2034)

- [`fs\file_create`](../../docs/core_catalog/bindings/fs.lm2#L2262)

  **Call shape [`gb_file_create`](../../docs/core_catalog/bindings/fs.lm2#L2262):**

  ```lm2
  fs\gb\file_create(input_file input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7794](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7794)

  Source: [gb.h:2022](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_03e369028914cfcf).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_create](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2022)

- [`fs\gb\file_open`](../../docs/core_catalog/bindings/fs.lm2#L2268)

  **Call shape [`gb_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2268):**

  ```lm2
  fs\gb\file_open(input_file input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7799)

  Source: [gb.h:2023](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_02cce8b6e229675f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_open](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2023)

- [`fs\file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2346)

  **Call shape [`gb_file_open_mode`](../../docs/core_catalog/bindings/fs.lm2#L2346):**

  ```lm2
  fs\gb\file_open_mode(input_file input_mode input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7701)

  Source: [gb.h:2024](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b59661983b80b74f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_open_mode](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2024)

- [`fs\lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2889)

  Close a file

  **Call shape [`lfs_file_close`](../../docs/core_catalog/bindings/fs.lm2#L2889):**

  ```lm2
  fs\littlefs\lfs_file_close(input_lfs input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6187)

  Source: [lfs.h:596](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L596) · [lfs.h:602](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_fac298f7bfa02e40).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_close](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L602)

- [`fs\lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2939)

  Open a file

  **Call shape [`lfs_file_open`](../../docs/core_catalog/bindings/fs.lm2#L2939):**

  ```lm2
  fs\littlefs\lfs_file_open(input_lfs input_file input_path input_flags)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6150)

  Source: [lfs.h:569](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L569) · [lfs.h:575](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_690940a9fd865800).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_open](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L575)

- [`fs\lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2958)

  Open a file with extra configuration

  **Call shape [`lfs_file_opencfg`](../../docs/core_catalog/bindings/fs.lm2#L2958):**

  ```lm2
  fs\littlefs\lfs_file_opencfg(input_lfs input_file input_path input_flags input_config)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6167)

  Source: [lfs.h:582](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L582) · [lfs.h:592](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_6e8b268b535e49a0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_opencfg](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L592)

### Buffers, properties and supporting operations

| Arguments | Meaning and use |
| --- | --- |
| `file`, `thefile`, `fs`, `fp`, `fd` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `fname`, `filename`, `from_path`, `to_path` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `data`, `key`, `perms`, `buffer`, `bufsize`, `cleanup`, `attributes`, `attr_mask` | File buffering/user data, cleanup/event callback, permissions and an attribute-change mask. Offset/bytes specifies a position change. |

- [`fs\SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4076)

  Registers a callback function that keeps track on operations on file headers. Do note, that this callback is called from within internal spiffs mechanisms. Any operations on the actual file system being callbacked from in this callback will mess things up for sure - do not do this. This can be used to track where files are and move around during garbage collection, which in turn can be used to build location tables in ram. Used in conjuction with SPIFFS_open_by_page this may improve performance when opening a lot of files. Must be invoked after mount.

  **Call shape [`SPIFFS_set_file_callback_func`](../../docs/core_catalog/bindings/fs.lm2#L4076):**

  ```lm2
  fs\spiffs\SPIFFS_set_file_callback_func(input_fs input_cb_func)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1286)

  Source: [spiffs.h:700](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L700) · [spiffs.h:714](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L714)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_f1174040a3d05cbb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_set_file_callback_func](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L714)

- [`fs\file_append`](../../docs/core_catalog/bindings/fs.lm2#L307)

  Append the specified file to another file. The new file does not need to exist, it will be created if required. Note that advanced filesystem permissions such as ACLs are not duplicated by this API. The target permissions (including duplicating the source file permissions) are assigned only when the target file does not yet exist.

  **Call shape [`apr_file_append`](../../docs/core_catalog/bindings/fs.lm2#L307):**

  ```lm2
  fs\apr\file_append(input_from_path input_to_path input_perms input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [copy.c:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fcopy.c&lang=en#line-110)

  Source: [apr_file_io.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L308) · [apr_file_io.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L323)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_81ded4b79e7ab9c0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L220)

  Set attributes of the specified file. #APR_FILE_ATTR_READONLY - make the file readonly #APR_FILE_ATTR_EXECUTABLE - make the file executable #APR_FILE_ATTR_HIDDEN - make the file hidden This function should be used in preference to explicit manipulation of the file permissions, because the operations to provide these attributes are platform specific and may involve more than simply setting permission bits.

  **Call shape [`apr_file_attrs_set`](../../docs/core_catalog/bindings/fs.lm2#L220):**

  ```lm2
  fs\apr\file_attrs_set(input_fname input_attributes input_attr_mask input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/filestat.c:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-141) · [os2/filestat.c:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-180) · [unix/filestat.c:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-184) · [win32/filestat.c:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-796)

  Source: [apr_file_io.h:862](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L862) · [apr_file_io.h:878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L878)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_b082afbc4ce7eb92).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L623)

  Give the specified apr file handle a new buffer It is possible to add a buffer to previously unbuffered file handles, the #APR_FOPEN_BUFFERED flag will be added to the file handle's flags. Likewise, with buffer=NULL and bufsize=0 arguments it is possible to make a previously buffered file handle unbuffered.

  **Call shape [`apr_file_buffer_set`](../../docs/core_catalog/bindings/fs.lm2#L623):**

  ```lm2
  fs\apr\file_buffer_set(input_thefile input_buffer input_bufsize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/buffer.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fbuffer.c&lang=en#line-20) · [unix/buffer.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fbuffer.c&lang=en#line-21) · [win32/buffer.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fbuffer.c&lang=en#line-20)

  Source: [apr_file_io.h:655](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L655) · [apr_file_io.h:666](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L666)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ac9e30e222cf1ef1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L759)

  Return the data associated with the current file.

  **Call shape [`apr_file_data_get`](../../docs/core_catalog/bindings/fs.lm2#L759):**

  ```lm2
  fs\apr\file_data_get(input_data input_key input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fileacc.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=en#line-108)

  Source: [apr_file_io.h:816](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L816) · [apr_file_io.h:822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L822)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_9492d6c0968a0290).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L559)

  Set the data associated with the current file.

  **Call shape [`apr_file_data_set`](../../docs/core_catalog/bindings/fs.lm2#L559):**

  ```lm2
  fs\apr\file_data_set(input_file input_data input_key input_cleanup)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fileacc.c:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=en#line-114)

  Source: [apr_file_io.h:825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L825) · [apr_file_io.h:832](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L832)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1b34cac6d3ac8dda).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L1060)

  Retrieve the flags that were passed into apr_file_open() when the file was opened.

  **Result:** apr_int32_t the flags

  **Call shape [`apr_file_flags_get`](../../docs/core_catalog/bindings/fs.lm2#L1060):**

  ```lm2
  fs\apr\file_flags_get(input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fileacc.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=en#line-29)

  Source: [apr_file_io.h:943](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L943) · [apr_file_io.h:948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L948)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_1046752e221e8a0b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L367)

  return the file name of the current file.

  **Call shape [`apr_file_name_get`](../../docs/core_catalog/bindings/fs.lm2#L367):**

  ```lm2
  fs\apr\file_name_get(input_new_path input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fileacc.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffileacc.c&lang=en#line-22)

  Source: [apr_file_io.h:808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L808) · [apr_file_io.h:813](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L813)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_5bd3395cb8ed3871).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L233)

  set the specified file's permission bits.

  **Call shape [`apr_file_perms_set`](../../docs/core_catalog/bindings/fs.lm2#L233):**

  ```lm2
  fs\apr\file_perms_set(input_fname input_perms)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/filestat.c:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-131) · [os2/filestat.c:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-128) · [unix/filestat.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-174) · [win32/filestat.c:567](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-567)

  Source: [apr_file_io.h:847](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L847) · [apr_file_io.h:859](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L859)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_57f929965ebd4766).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L871)

  Move the specified file descriptor to a new pool Unlike apr_file_dup2(), this function doesn't do an OS dup() operation on the underlying descriptor; it just moves the descriptor's apr_file_t wrapper to a new pool. The new pool need not be an ancestor of old_file's pool. After calling this function, old_file may not be used

  **Call shape [`apr_file_setaside`](../../docs/core_catalog/bindings/fs.lm2#L871):**

  ```lm2
  fs\apr\file_setaside(input_new_file input_old_file input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/filedup.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffiledup.c&lang=en#line-85) · [unix/filedup.c:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffiledup.c&lang=en#line-140) · [win32/filedup.c:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffiledup.c&lang=en#line-189)

  Source: [apr_file_io.h:640](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L640) · [apr_file_io.h:651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L651)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_27b8c0e3e4ff41ed).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L453)

  Truncate the file's length to the specified offset The read/write file offset is repositioned to offset.

  **Call shape [`apr_file_trunc`](../../docs/core_catalog/bindings/fs.lm2#L453):**

  ```lm2
  fs\apr\file_trunc(input_fp input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/seek.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fseek.c&lang=en#line-107) · [unix/seek.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fseek.c&lang=en#line-99) · [win32/seek.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fseek.c&lang=en#line-157)

  Source: [apr_file_io.h:935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L935) · [apr_file_io.h:941](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L941)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_c74c947e0c5d767e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1531)

  Divide a physical drive into some partitions

  **Call shape [`f_fdisk`](../../docs/core_catalog/bindings/fs.lm2#L1531):**

  ```lm2
  fs\fatfs\f_fdisk(input_pdrv input_ptbl input_work)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:6554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6554)

  Source: [ff.h:351](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L351) · [ff.c:6555](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6555)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_ac57f737ccf36558).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1424)

  Set current code page

  **Call shape [`f_setcp`](../../docs/core_catalog/bindings/fs.lm2#L1424):**

  ```lm2
  fs\fatfs\f_setcp(input_cp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:7232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7232)

  Source: [ff.h:352](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L352) · [ff.c:7233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7233)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_162b2d1a5b8bec64).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2484)

  **Call shape [`gb_file_free_contents`](../../docs/core_catalog/bindings/fs.lm2#L2484):**

  ```lm2
  fs\gb\file_free_contents(input_fc)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8063)

  Source: [gb.h:2053](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_761b154322dc8fd6).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_free_contents](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2053)

- [`fs\file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2438)

  **Call shape [`gb_file_has_changed`](../../docs/core_catalog/bindings/fs.lm2#L2438):**

  ```lm2
  fs\gb\file_has_changed(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7806](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7806)

  Source: [gb.h:2040](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_dee8d3e8285f6394).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_has_changed](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2040)

- [`fs\file_move`](../../docs/core_catalog/bindings/fs.lm2#L2064)

  **Call shape [`gb_file_move`](../../docs/core_catalog/bindings/fs.lm2#L2064):**

  ```lm2
  fs\gb\file_move(input_existing_filename input_new_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:7950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7950) · [gb.h:8018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8018)

  Source: [gb.h:2060](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_474004d76d4a09e4).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_move](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2060)

- [`fs\file_name`](../../docs/core_catalog/bindings/fs.lm2#L2447)

  **Call shape [`gb_file_name`](../../docs/core_catalog/bindings/fs.lm2#L2447):**

  ```lm2
  fs\gb\file_name(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7804)

  Source: [gb.h:2038](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_ec3d9848c7b259b0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_name](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2038)

- [`fs\file_new`](../../docs/core_catalog/bindings/fs.lm2#L2332)

  **Call shape [`gb_file_new`](../../docs/core_catalog/bindings/fs.lm2#L2332):**

  ```lm2
  fs\gb\file_new(input_file input_fd input_ops input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7684)

  Source: [gb.h:2025](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_c4b9bf1c4e91af21).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_new](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2025)

- [`fs\file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2358)

  **Call shape [`gb_file_skip`](../../docs/core_catalog/bindings/fs.lm2#L2358):**

  ```lm2
  fs\gb\file_skip(input_file input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7777)

  Source: [gb.h:2032](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6e2ddd6689a36a24).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_skip](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2032)

<a id="purpose-reading"></a>
## Reading and seeking

Track the actual number of bytes read, which can be less than requested. Seeking changes the current file position; end of file and errors are checked according to the selected API.

| Arguments | Meaning and use |
| --- | --- |
| `file`, `thefile`, `fs`, `lfs`, `fh`, `fp`, `storage`, `dp` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filepath` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `buffer`, `size`, `len`, `buf`, `buff`, `nbytes`, `bytes_read`, `destination` | Destination buffer and requested byte count. Bytes_read/br or the API’s counter receives the actual count, which can be smaller than requested. |
| `offset`, `whence`, `ch`, `offs`, `off`, `ofs`, `fptr`, `where` | Seek offset and origin, or storage for one character. Zero_terminate requests NUL termination in the corresponding string-reading variant. |

- [`fs\ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3698)

  Synchronously read a file from a storage container into a client-provided buffer.

  **Result:** true if the file was read or false on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_ReadStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3698):**

  ```lm2
  fs\sdl\ReadStorageFile(input_storage input_path input_destination input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-244)

  Source: [SDL_storage.h:483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L483) · [SDL_storage.h:504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L504)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_aa12b3b3e250ad1a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_ReadStorageFile](https://wiki.libsdl.org/SDL3/SDL_ReadStorageFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3768)

  Checks if the storage container is ready to use.

  **Result:** true if the container is ready, false otherwise.

  **Call shape [`SDL_StorageReady`](../../docs/core_catalog/bindings/fs.lm2#L3768):**

  ```lm2
  fs\sdl\StorageReady(input_storage)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-217)

  Source: [SDL_storage.h:452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L452) · [SDL_storage.h:465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L465)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6408e5f648424621).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_StorageReady](https://wiki.libsdl.org/SDL3/SDL_StorageReady) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4029)

  Check if EOF reached.

  **Call shape [`SPIFFS_eof`](../../docs/core_catalog/bindings/fs.lm2#L4029):**

  ```lm2
  fs\spiffs\SPIFFS_eof(input_fs input_fh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1238)

  Source: [spiffs.h:686](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L686) · [spiffs.h:691](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L691)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_cb9acf17835425ae).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_eof](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L691)

- [`fs\SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4179)

  Moves the read/write file offset. Resulting offset is returned or negative if error. lseek(fs, fd, 0, SPIFFS_SEEK_CUR) will thus return current offset.

  **Call shape [`SPIFFS_lseek`](../../docs/core_catalog/bindings/fs.lm2#L4179):**

  ```lm2
  fs\spiffs\SPIFFS_lseek(input_fs input_fh input_offs input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-599)

  Source: [spiffs.h:473](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L473) · [spiffs.h:483](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L483)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5cc8653fdc3557d3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_lseek](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L483)

- [`fs\SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4109)

  Reads from given filehandle.

  **Result:** number of bytes read, or -1 if error

  **Call shape [`SPIFFS_read`](../../docs/core_catalog/bindings/fs.lm2#L4109):**

  ```lm2
  fs\spiffs\SPIFFS_read(input_fs input_fh input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-424)

  Source: [spiffs.h:453](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L453) · [spiffs.h:461](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L461)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5066c634cb8c45e1).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_read](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L461)

- [`fs\SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L3834)

  Reads a directory into given spifs_dirent struct.

  **Result:** null if error or end of stream, else given dirent is returned

  **Call shape [`SPIFFS_readdir`](../../docs/core_catalog/bindings/fs.lm2#L3834):**

  ```lm2
  fs\spiffs\SPIFFS_readdir(input_d input_e)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1103)

  Source: [spiffs.h:593](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L593) · [spiffs.h:599](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L599)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_b4ad350957b1335f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_readdir](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L599)

- [`fs\SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4060)

  Get position in file.

  **Call shape [`SPIFFS_tell`](../../docs/core_catalog/bindings/fs.lm2#L4060):**

  ```lm2
  fs\spiffs\SPIFFS_tell(input_fs input_fh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1262)

  Source: [spiffs.h:693](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L693) · [spiffs.h:698](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L698)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_fd1061728c57b3a0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_tell](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L698)

- [`fs\file_eof`](../../docs/core_catalog/bindings/fs.lm2#L1080)

  Are we at the end of the file Returns #APR_EOF if we are at the end of file, #APR_SUCCESS otherwise.

  **Call shape [`apr_file_eof`](../../docs/core_catalog/bindings/fs.lm2#L1080):**

  ```lm2
  fs\apr\file_eof(input_fptr)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-216) · [unix/open.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-325) · [win32/open.c:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-671)

  Source: [apr_file_io.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L328) · [apr_file_io.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L333)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_ac8f030924868b5c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_getc`](../../docs/core_catalog/bindings/fs.lm2#L730)

  Read a character from the specified file.

  **Call shape [`apr_file_getc`](../../docs/core_catalog/bindings/fs.lm2#L730):**

  ```lm2
  fs\apr\file_getc(input_ch input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-249) · [unix/readwrite.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-301) · [win32/readwrite.c:557](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-557)

  Source: [apr_file_io.h:567](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L567) · [apr_file_io.h:572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L572)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_19695abc2f106907).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_gets`](../../docs/core_catalog/bindings/fs.lm2#L717)

  Read a line from the specified file The buffer will be NUL-terminated if any characters are stored. The newline at the end of the line will not be stripped.

  **Call shape [`apr_file_gets`](../../docs/core_catalog/bindings/fs.lm2#L717):**

  ```lm2
  fs\apr\file_gets(input_str input_len input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-317) · [unix/readwrite.c:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-413) · [win32/readwrite.c:583](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-583)

  Source: [apr_file_io.h:581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L581) · [apr_file_io.h:589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L589)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_d47bd9b96bb6d82a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_read`](../../docs/core_catalog/bindings/fs.lm2#L577)

  Read data from the specified file. apr_file_read() will read up to the specified number of bytes, but never more. If there isn't enough data to fill that number of bytes, all of the available data is read. The third argument is modified to reflect the number of bytes read. If a char was put back into the stream via ungetc, it will be the first character returned.

  **Call shape [`apr_file_read`](../../docs/core_catalog/bindings/fs.lm2#L577):**

  ```lm2
  fs\apr\file_read(input_thefile input_buf input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-27) · [unix/readwrite.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-85) · [win32/readwrite.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-227)

  Source: [apr_file_io.h:436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L436) · [apr_file_io.h:453](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L453)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7316e6875aa50689).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L542)

  Read data from the specified file, ensuring that the buffer is filled before returning. apr_file_read_full() will read up to the specified number of bytes, but never more. If there isn't enough data to fill that number of bytes, then the process/thread will block until it is available or EOF is reached. If a char was put back into the stream via ungetc, it will be the first character returned.

  **Call shape [`apr_file_read_full`](../../docs/core_catalog/bindings/fs.lm2#L542):**

  ```lm2
  fs\apr\file_read_full(input_thefile input_buf input_nbytes input_bytes_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fullrw.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=en#line-20)

  Source: [apr_file_io.h:493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L493) · [apr_file_io.h:513](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L513)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_df6e4d6aaea5281c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L470)

  Move the read/write file offset to a specified byte within a file. #APR_SET -- set the offset to offset #APR_CUR -- add the offset to the current position #APR_END -- add the offset to the current file size The third argument is modified to be the offset the pointer was actually moved to.

  **Call shape [`apr_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L470):**

  ```lm2
  fs\apr\file_seek(input_thefile input_where input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/seek.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fseek.c&lang=en#line-56) · [unix/seek.c:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fseek.c&lang=en#line-52) · [win32/seek.c:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fseek.c&lang=en#line-72)

  Source: [apr_file_io.h:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L676) · [apr_file_io.h:687](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L687)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12cbfb044421a2ec).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L200)

  Put a character back onto a specified stream.

  **Call shape [`apr_file_ungetc`](../../docs/core_catalog/bindings/fs.lm2#L200):**

  ```lm2
  fs\apr\file_ungetc(input_ch input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-242) · [unix/readwrite.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-295) · [win32/readwrite.c:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-551)

  Source: [apr_file_io.h:574](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L574) · [apr_file_io.h:579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L579)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_077f3893eb90d63e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1742)

  Get current directory

  **Call shape [`f_getcwd`](../../docs/core_catalog/bindings/fs.lm2#L1742):**

  ```lm2
  fs\fatfs\f_getcwd(input_buff input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4424)

  Source: [ff.h:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L343) · [ff.c:4425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4425)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_7191cb83e00d0cab).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1757)

  Get a string from the file

  **Call shape [`f_gets`](../../docs/core_catalog/bindings/fs.lm2#L1757):**

  ```lm2
  fs\fatfs\f_gets(input_buff input_len input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:6594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6594)

  Source: [ff.h:356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L356) · [ff.c:6595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6595)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0f9485a2f0b0de64).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1648)

  Move file pointer of the file object

  **Call shape [`f_lseek`](../../docs/core_catalog/bindings/fs.lm2#L1648):**

  ```lm2
  fs\fatfs\f_lseek(input_fp input_ofs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4560)

  Source: [ff.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L327) · [ff.c:4561](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4561)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_52fdb19ad85e85a2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_read`](../../docs/core_catalog/bindings/fs.lm2#L1714)

  Read data from the file

  **Call shape [`f_read`](../../docs/core_catalog/bindings/fs.lm2#L1714):**

  ```lm2
  fs\fatfs\f_read(input_fp input_buff input_btr input_br)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4001)

  Source: [ff.h:325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L325) · [ff.c:4005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4005)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_59fbb6e1ff4223b9).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1590)

  Read a directory item

  **Call shape [`f_readdir`](../../docs/core_catalog/bindings/fs.lm2#L1590):**

  ```lm2
  fs\fatfs\f_readdir(input_dp input_fno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4816](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4816)

  Source: [ff.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L332) · [ff.c:4817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4817)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_4d5f0efef7654c48).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Directory (computing)](https://en.wikipedia.org/wiki/Directory_%28computing%29) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_read`](../../docs/core_catalog/bindings/fs.lm2#L2394)

  **Call shape [`gb_file_read`](../../docs/core_catalog/bindings/fs.lm2#L2394):**

  ```lm2
  fs\gb\file_read(input_file input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7790)

  Source: [gb.h:2035](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_144a5a6b55ac0d77).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_read](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2035)

- [`fs\file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2410)

  **Call shape [`gb_file_read_at`](../../docs/core_catalog/bindings/fs.lm2#L2410):**

  ```lm2
  fs\gb\file_read_at(input_file input_buffer input_size input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7754](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7754)

  Source: [gb.h:2028](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_6df142cd4568c230).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_read_at](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2028)

- [`fs\file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2428)

  **Call shape [`gb_file_read_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2428):**

  ```lm2
  fs\gb\file_read_at_check(input_file input_buffer input_size input_offset input_bytes_read)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7743)

  Source: [gb.h:2026](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_4266d094b7a15631).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_read_at_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2026)

- [`fs\file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2250)

  **Call shape [`gb_file_read_contents`](../../docs/core_catalog/bindings/fs.lm2#L2250):**

  ```lm2
  fs\gb\file_read_contents(input_a input_zero_terminate input_filepath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:8040](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8040)

  Source: [gb.h:2052](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_116d1014a0058092).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_read_contents](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2052)

- [`fs\gb\file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2369)

  **Call shape [`gb_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L2369):**

  ```lm2
  fs\gb\file_seek(input_file input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7762)

  Source: [gb.h:2030](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_50077bcd4d58b0e3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_seek](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2030)

- [`fs\file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2465)

  **Call shape [`gb_file_seek_to_end`](../../docs/core_catalog/bindings/fs.lm2#L2465):**

  ```lm2
  fs\gb\file_seek_to_end(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7769)

  Source: [gb.h:2031](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_0aaf7e7296ef4ae3).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_seek_to_end](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2031)

- [`fs\file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2475)

  **Call shape [`gb_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2475):**

  ```lm2
  fs\gb\file_tell(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7784)

  Source: [gb.h:2033](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_bc5e55abee7354fd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_tell](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2033)

- [`fs\lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L3024)

  Read data from file

  **Call shape [`lfs_file_read`](../../docs/core_catalog/bindings/fs.lm2#L3024):**

  ```lm2
  fs\littlefs\lfs_file_read(input_lfs input_file input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6219)

  Source: [lfs.h:610](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L610) · [lfs.h:614](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_10fd33f8982a93bb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_read](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L614)

- [`fs\lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2896)

  Change the position of the file to the beginning of the file

  **Call shape [`lfs_file_rewind`](../../docs/core_catalog/bindings/fs.lm2#L2896):**

  ```lm2
  fs\littlefs\lfs_file_rewind(input_lfs input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6305)

  Source: [lfs.h:648](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L648) · [lfs.h:652](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_1ce652a11d5ec996).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_rewind](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L652)

- [`fs\lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3007)

  Change the position of the file

  **Call shape [`lfs_file_seek`](../../docs/core_catalog/bindings/fs.lm2#L3007):**

  ```lm2
  fs\littlefs\lfs_file_seek(input_lfs input_file input_off input_whence)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6255)

  Source: [lfs.h:628](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L628) · [lfs.h:632](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_fd0262a1d612a677).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_seek](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L632)

- [`fs\lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2922)

  Return the position of the file

  **Call shape [`lfs_file_tell`](../../docs/core_catalog/bindings/fs.lm2#L2922):**

  ```lm2
  fs\littlefs\lfs_file_tell(input_lfs input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6290)

  Source: [lfs.h:642](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L642) · [lfs.h:646](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_695b3e309f358952).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_tell](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L646)

<a id="example-capi_5066c634cb8c45e1"></a>
### Call template: `fs\SPIFFS_read`

Read a fixture file containing the three bytes LMX and obtain a native byte count of 3.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @fs\spiffs\spiffs: fs
        fs\spiffs\spiffs_file: fh
        @: buf
        fs\spiffs\s32_t: len
        return: fs\spiffs\s32_t
        run:
            return: fs\SPIFFS_read(fs fh buf len)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `fs` | A successfully mounted fixture-owned SPIFFS instance backed by test RAM. |
| `fh` | A valid readable descriptor positioned at the start of a file whose exact content is LMX. |
| `buf` | An admitted writable three-byte buffer. |
| `len` | `3` — Maximum read length. |

Conditions of this example:

- Use the pinned spiffs_config.h, matching typedef widths, and read/write/erase callbacks over a test memory region.
- The fixture verifies mount, file creation and reopen results before admitting the read; callbacks complete synchronously.
- The fixture owns the filesystem state, working buffers and descriptor. Close the descriptor before unmounting; no real flash device is altered.

The check expects the native result: `3`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| The three file bytes; no terminator is added. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[76, 77, 88]` |

[LMX example](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2#L67) · [LMX test](../../docs/core_catalog/bindings/storage_extra_spiffs.help.lm2#L89)

Test execution status: `NOT_RUN`.

<a id="example-capi_59fbb6e1ff4223b9"></a>
### Call template: `fs\f_read`

Read a three-byte file LMX using a four-byte destination, checking FR_OK and the three-byte output count.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        @fs\fatfs\FIL: fp
        @: buff
        fs\fatfs\UINT: btr
        @fs\fatfs\UINT: br
        return: fs\fatfs\FRESULT
        run:
            return: fs\f_read(fp buff btr br)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `fp` | A valid open FIL at offset zero for a fixture-owned read-only file containing exactly the bytes LMX. |
| `buff` | An admitted writable four-byte destination buffer. |
| `btr` | `4` — Requested maximum byte count. |
| `br` | A writable native UINT output slot for the byte count. |

Conditions of this example:

- Use a RAM-backed or isolated test volume with the retained ffconf.h and matching diskio implementation; no real filesystem is reformatted.
- Check mount and file-open results before calling the file operation.
- The fixture owns the mounted volume and FIL. Keep the file open through the call, then close and unmount via FatFs.

The check expects the native result: `0`.

The check observes the result and output data:

| Observation | Expected |
| --- | --- |
| EOF truncates the requested count to the three bytes actually available. | `3` |
| The file's exact bytes; the API does not append a string terminator. Return exactly these published output bytes as a live LMX []u8 array; comparison is performed by the LMX check. | `[76, 77, 88]` |

[LMX example](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2#L68) · [LMX test](../../docs/core_catalog/bindings/storage_extra_fatfs.help.lm2#L96)

Test execution status: `NOT_RUN`.

<a id="purpose-writing"></a>
## Writing and modifying files

Writing transfers bytes to a file and reports its result. Flush or sync persists buffered changes; truncation, renaming and removal are separate operations.

| Arguments | Meaning and use |
| --- | --- |
| `thefile`, `file`, `fp`, `fs`, `lfs`, `fh`, `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `oldpath`, `newpath`, `from_path`, `to_path`, `filename` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `size`, `buffer`, `nbytes`, `buf`, `bytes_written`, `vec`, `nvec`, `source` | Source bytes and count; bytes_written/bf receives the actual count written. Vec/nvec supplies a buffer array for writev. |
| `str`, `offset`, `varargs`, `fsz`, `new_size`, `format`, `ch` | Write position or a new file size; format/varargs and str/ch supplies formatted text, a string or a character. |

- [`fs\CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3409)

  Copy a file.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CopyFile`](../../docs/core_catalog/bindings/fs.lm2#L3409):**

  ```lm2
  fs\sdl\CopyFile(input_oldpath input_newpath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_filesystem.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Ffilesystem%2FSDL_filesystem.c&lang=en#line-47)

  Source: [SDL_filesystem.h:412](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L412) · [SDL_filesystem.h:454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_filesystem.h#L454)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_488ec7a9ef294808).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CopyFile](https://wiki.libsdl.org/SDL3/SDL_CopyFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3597)

  Copy a file in a writable storage container.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_CopyStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3597):**

  ```lm2
  fs\sdl\CopyStorageFile(input_storage input_oldpath input_newpath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-363)

  Source: [SDL_storage.h:596](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L596) · [SDL_storage.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_591e50dac0874ec8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_CopyStorageFile](https://wiki.libsdl.org/SDL3/SDL_CopyStorageFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3646)

  Synchronously write a file from client memory into a storage container.

  **Result:** true if the file was written or false on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_WriteStorageFile`](../../docs/core_catalog/bindings/fs.lm2#L3646):**

  ```lm2
  fs\sdl\WriteStorageFile(input_storage input_path input_source input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-265)

  Source: [SDL_storage.h:506](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L506) · [SDL_storage.h:522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_95b9256cd3268895).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_WriteStorageFile](https://wiki.libsdl.org/SDL3/SDL_WriteStorageFile) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4036)

  Flushes all pending write operations from cache for given file

  **Call shape [`SPIFFS_fflush`](../../docs/core_catalog/bindings/fs.lm2#L4036):**

  ```lm2
  fs\spiffs\SPIFFS_fflush(input_fs input_fh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-877)

  Source: [spiffs.h:524](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L524) · [spiffs.h:529](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L529)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_cbcbaa717885764c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_fflush](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L529)

- [`fs\SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4043)

  Removes a file by filehandle

  **Call shape [`SPIFFS_fremove`](../../docs/core_catalog/bindings/fs.lm2#L4043):**

  ```lm2
  fs\spiffs\SPIFFS_fremove(input_fs input_fh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-694)

  Source: [spiffs.h:492](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L492) · [spiffs.h:497](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L497)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_b0f084af325fcfbc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_fremove](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L497)

- [`fs\SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4195)

  Truncates a file at given size

  **Result:** 0 on success, error code otherwise

  **Call shape [`SPIFFS_ftruncate`](../../docs/core_catalog/bindings/fs.lm2#L4195):**

  ```lm2
  fs\spiffs\SPIFFS_ftruncate(input_fs input_fh input_new_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-729)

  Source: [spiffs.h:499](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L499) · [spiffs.h:506](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L506)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_00062190d14f2844).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ftruncate](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L506)

- [`fs\SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L3847)

  Removes a file by path

  **Call shape [`SPIFFS_remove`](../../docs/core_catalog/bindings/fs.lm2#L3847):**

  ```lm2
  fs\spiffs\SPIFFS_remove(input_fs input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-651)

  Source: [spiffs.h:485](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L485) · [spiffs.h:490](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L490)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_d73c4f68368b6d7d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_remove](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L490)

- [`fs\SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L3862)

  Renames a file

  **Call shape [`SPIFFS_rename`](../../docs/core_catalog/bindings/fs.lm2#L3862):**

  ```lm2
  fs\spiffs\SPIFFS_rename(input_fs input_old input_newPath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-915)

  Source: [spiffs.h:538](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L538) · [spiffs.h:544](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L544)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_4fdf5f03beb3949b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_rename](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L544)

- [`fs\SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4119)

  Writes to given filehandle.

  **Result:** number of bytes written, or -1 if error

  **Call shape [`SPIFFS_write`](../../docs/core_catalog/bindings/fs.lm2#L4119):**

  ```lm2
  fs\spiffs\SPIFFS_write(input_fs input_fh input_buf input_len)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-458)

  Source: [spiffs.h:463](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L463) · [spiffs.h:471](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9d3ee9e9dc17d877).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_write](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L471)

- [`fs\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L318)

  Copy the specified file to another file. The new file does not need to exist, it will be created if required.

  **Call shape [`apr_file_copy`](../../docs/core_catalog/bindings/fs.lm2#L318):**

  ```lm2
  fs\apr\file_copy(input_from_path input_to_path input_perms input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [copy.c:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fcopy.c&lang=en#line-99)

  Source: [apr_file_io.h:291](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L291) · [apr_file_io.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_622f6a0911a2975c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L1100)

  Transfer all file modified data to disk.

  **Call shape [`apr_file_datasync`](../../docs/core_catalog/bindings/fs.lm2#L1100):**

  ```lm2
  fs\apr\file_datasync(input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-312) · [unix/readwrite.c:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-377) · [win32/readwrite.c:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-729)

  Source: [apr_file_io.h:611](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L611) · [apr_file_io.h:615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L615)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_0a844364560d5893).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_flush`](../../docs/core_catalog/bindings/fs.lm2#L1106)

  Flush the file's buffer.

  **Call shape [`apr_file_flush`](../../docs/core_catalog/bindings/fs.lm2#L1106):**

  ```lm2
  fs\apr\file_flush(input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-284) · [unix/readwrite.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-338) · [win32/readwrite.c:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-689)

  Source: [apr_file_io.h:599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L599) · [apr_file_io.h:603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L603)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_16b398c43792622f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_link`](../../docs/core_catalog/bindings/fs.lm2#L170)

  Create a hard link to the specified file. Both files must reside on the same device.

  **Call shape [`apr_file_link`](../../docs/core_catalog/bindings/fs.lm2#L170):**

  ```lm2
  fs\apr\file_link(input_from_path input_to_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [unix/open.c:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-409) · [win32/open.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-588)

  Source: [apr_file_io.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L282) · [apr_file_io.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L288)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_7a67f89a6fdcaa8e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_printf`](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6556b8497bfb4ee7)

  Write a string to a file using a printf format. ... The values to substitute in the format string

  **Result:** The number of bytes written

  **Call form `apr_file_printf`:** variadic arguments require a finite typed specialization

  **C implementation — source variants:** [os2/readwrite.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-353) · [unix/readwrite.c:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-512) · [win32/readwrite.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-752)

  Source: [apr_file_io.h:836](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L836) · [apr_file_io.h:843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L843)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_6556b8497bfb4ee7).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_putc`](../../docs/core_catalog/bindings/fs.lm2#L193)

  Write a character into the specified file.

  **Call shape [`apr_file_putc`](../../docs/core_catalog/bindings/fs.lm2#L193):**

  ```lm2
  fs\apr\file_putc(input_ch input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-222) · [unix/readwrite.c:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-288) · [win32/readwrite.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-544)

  Source: [apr_file_io.h:560](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L560) · [apr_file_io.h:565](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L565)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dabc8e32d904d8aa).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_puts`](../../docs/core_catalog/bindings/fs.lm2#L393)

  Write the string into the specified file.

  **Call shape [`apr_file_puts`](../../docs/core_catalog/bindings/fs.lm2#L393):**

  ```lm2
  fs\apr\file_puts(input_str input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-275) · [unix/readwrite.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-308) · [win32/readwrite.c:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-576)

  Source: [apr_file_io.h:592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L592) · [apr_file_io.h:597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L597)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_8b179abc63941d00).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L426)

  Delete the specified file. If the file is open, it won't be removed until all instances are closed.

  **Call shape [`apr_file_remove`](../../docs/core_catalog/bindings/fs.lm2#L426):**

  ```lm2
  fs\apr\file_remove(input_path input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-154) · [unix/open.c:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-258) · [win32/open.c:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-508)

  Source: [apr_file_io.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L260) · [apr_file_io.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L267)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_70800fd3450d4b86).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_rename`](../../docs/core_catalog/bindings/fs.lm2#L333)

  Rename the specified file.

  **Call shape [`apr_file_rename`](../../docs/core_catalog/bindings/fs.lm2#L333):**

  ```lm2
  fs\apr\file_rename(input_from_path input_to_path input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/open.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fopen.c&lang=en#line-162) · [unix/open.c:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fopen.c&lang=en#line-268) · [win32/open.c:531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fopen.c&lang=en#line-531)

  Source: [apr_file_io.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L269) · [apr_file_io.h:278](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_03437c3735bb5f9b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_sync`](../../docs/core_catalog/bindings/fs.lm2#L1112)

  Transfer all file modified data and metadata to disk.

  **Call shape [`apr_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L1112):**

  ```lm2
  fs\apr\file_sync(input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-307) · [unix/readwrite.c:353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-353) · [win32/readwrite.c:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-714)

  Source: [apr_file_io.h:605](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L605) · [apr_file_io.h:609](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L609)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2eba101bfc2753c6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_write`](../../docs/core_catalog/bindings/fs.lm2#L507)

  Write data to the specified file. apr_file_write() will write up to the specified number of bytes, but never more. If the OS cannot write that many bytes, it will write as many as it can. The third argument is modified to reflect the * number of bytes written.

  **Call shape [`apr_file_write`](../../docs/core_catalog/bindings/fs.lm2#L507):**

  ```lm2
  fs\apr\file_write(input_thefile input_buf input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-125) · [unix/readwrite.c:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-147) · [win32/readwrite.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-368)

  Source: [apr_file_io.h:456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L456) · [apr_file_io.h:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L471)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bb33ed27d5708a6e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L490)

  Write data to the specified file, ensuring that all of the data is written before returning. apr_file_write_full() will write up to the specified number of bytes, but never more. If the OS cannot write that many bytes, the process/thread will block until they can be written. Exceptional error such as "out of space" or "pipe closed" will terminate with an error.

  **Call shape [`apr_file_write_full`](../../docs/core_catalog/bindings/fs.lm2#L490):**

  ```lm2
  fs\apr\file_write_full(input_thefile input_buf input_nbytes input_bytes_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fullrw.c:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=en#line-42)

  Source: [apr_file_io.h:517](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L517) · [apr_file_io.h:537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L537)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_defbdecafd6ab312).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_writev`](../../docs/core_catalog/bindings/fs.lm2#L642)

  Write data from iovec array to the specified file. It is possible for both bytes to be written and an error to be returned. #APR_EINTR is never returned.

  **Call shape [`apr_file_writev`](../../docs/core_catalog/bindings/fs.lm2#L642):**

  ```lm2
  fs\apr\file_writev(input_thefile input_vec input_nvec input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/readwrite.c:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Freadwrite.c&lang=en#line-198) · [unix/readwrite.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Freadwrite.c&lang=en#line-227) · [win32/readwrite.c:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Freadwrite.c&lang=en#line-521)

  Source: [apr_file_io.h:474](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L474) · [apr_file_io.h:489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L489)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_3886f11bc50ef52a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L653)

  Write data from iovec array to the specified file, ensuring that all of the data is written before returning. apr_file_writev_full() is available even if the underlying operating system doesn't provide writev().

  **Call shape [`apr_file_writev_full`](../../docs/core_catalog/bindings/fs.lm2#L653):**

  ```lm2
  fs\apr\file_writev_full(input_thefile input_vec input_nvec input_nbytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [fullrw.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffullrw.c&lang=en#line-65)

  Source: [apr_file_io.h:543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L543) · [apr_file_io.h:556](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L556)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_263aea955ed78401).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1663)

  Allocate a contiguous block to the file

  **Call shape [`f_expand`](../../docs/core_catalog/bindings/fs.lm2#L1663):**

  ```lm2
  fs\fatfs\f_expand(input_fp input_fsz input_opt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5731)

  Source: [ff.h:348](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L348) · [ff.c:5732](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5732)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_d54c3636327add94).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1697)

  Forward data to the stream

  **Call shape [`f_forward`](../../docs/core_catalog/bindings/fs.lm2#L1697):**

  ```lm2
  fs\fatfs\f_forward(input_fp input_func input_btf input_bf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5827)

  Source: [ff.h:347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L347) · [ff.c:5831](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5831)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_b164a46a855ab0ee).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_printf`](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_2dd15c3e258451ba)

  Put a formatted string to the file

  **Call form `f_printf`:** variadic arguments require a finite typed specialization

  **C implementation:** [ff.c:7063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-7063)

  Source: [ff.h:355](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L355) · [ff.c:7064](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L7064)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_2dd15c3e258451ba).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1557)

  Put a character to the file

  **Call shape [`f_putc`](../../docs/core_catalog/bindings/fs.lm2#L1557):**

  ```lm2
  fs\fatfs\f_putc(input_c input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:6900](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6900)

  Source: [ff.h:353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L353) · [ff.c:6901](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6901)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_0a164f301bf89b8c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1800)

  Put a string to the file

  **Call shape [`f_puts`](../../docs/core_catalog/bindings/fs.lm2#L1800):**

  ```lm2
  fs\fatfs\f_puts(input_str input_cp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:6920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-6920)

  Source: [ff.h:354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L354) · [ff.c:6922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L6922)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_d1566d0689001688).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1935)

  Rename/Move a file or directory

  **Call shape [`f_rename`](../../docs/core_catalog/bindings/fs.lm2#L1935):**

  ```lm2
  fs\fatfs\f_rename(input_path_old input_path_new)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5266)

  Source: [ff.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L337) · [ff.c:5268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5268)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_88250c5e2d917287).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1906)

  Flush cached data of the writing file

  **Call shape [`f_sync`](../../docs/core_catalog/bindings/fs.lm2#L1906):**

  ```lm2
  fs\fatfs\f_sync(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4223)

  Source: [ff.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L329) · [ff.c:4224](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4224)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_70c715ab40f8b4d8).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1912)

  Truncate the file

  **Call shape [`f_truncate`](../../docs/core_catalog/bindings/fs.lm2#L1912):**

  ```lm2
  fs\fatfs\f_truncate(input_fp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5041](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5041)

  Source: [ff.h:328](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L328) · [ff.c:5042](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5042)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_414c58f1bb7b512d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1963)

  Delete an existing file or directory

  **Call shape [`f_unlink`](../../docs/core_catalog/bindings/fs.lm2#L1963):**

  ```lm2
  fs\fatfs\f_unlink(input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5092](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5092)

  Source: [ff.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L336) · [ff.c:5093](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5093)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_cb32b6184aa1540f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_write`](../../docs/core_catalog/bindings/fs.lm2#L1680)

  Write data to the file

  **Call shape [`f_write`](../../docs/core_catalog/bindings/fs.lm2#L1680):**

  ```lm2
  fs\fatfs\f_write(input_fp input_buff input_btw input_bw)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4102)

  Source: [ff.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L326) · [ff.c:4105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4105)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_39ebf2fc77beda30).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\gb\file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2236)

  **Call shape [`gb_file_copy`](../../docs/core_catalog/bindings/fs.lm2#L2236):**

  ```lm2
  fs\gb\file_copy(input_existing_filename input_new_filename input_fail_if_exists)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7931) · [gb.h:7998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7998)

  Source: [gb.h:2059](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_1559058ac8a22cb6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_copy](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2059)

- [`fs\gb\file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2073)

  **Call shape [`gb_file_remove`](../../docs/core_catalog/bindings/fs.lm2#L2073):**

  ```lm2
  fs\gb\file_remove(input_filename)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:7969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7969) · [gb.h:8025](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-8025)

  Source: [gb.h:2061](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a60b72607ee02635).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_remove](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2061)

- [`fs\file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2380)

  **Call shape [`gb_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2380):**

  ```lm2
  fs\gb\file_truncate(input_file input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:7841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7841) · [gb.h:7894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7894)

  Source: [gb.h:2039](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_7fa0e0d40894c993).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_truncate](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2039)

- [`fs\gb\file_write`](../../docs/core_catalog/bindings/fs.lm2#L2282)

  **Call shape [`gb_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2282):**

  ```lm2
  fs\gb\file_write(input_file input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7791)

  Source: [gb.h:2036](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_e49789aceb5d7098).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_write](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2036)

- [`fs\file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2298)

  **Call shape [`gb_file_write_at`](../../docs/core_catalog/bindings/fs.lm2#L2298):**

  ```lm2
  fs\gb\file_write_at(input_file input_buffer input_size input_offset)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7758)

  Source: [gb.h:2029](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_96319c4b6766be36).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_write_at](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2029)

- [`fs\file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2316)

  **Call shape [`gb_file_write_at_check`](../../docs/core_catalog/bindings/fs.lm2#L2316):**

  ```lm2
  fs\gb\file_write_at_check(input_file input_buffer input_size input_offset input_bytes_written)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [gb.h:7748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7748)

  Source: [gb.h:2027](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_24ae88842ef7d9bb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_write_at_check](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2027)

- [`fs\lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L2903)

  Synchronize a file on storage

  **Call shape [`lfs_file_sync`](../../docs/core_catalog/bindings/fs.lm2#L2903):**

  ```lm2
  fs\littlefs\lfs_file_sync(input_lfs input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6203)

  Source: [lfs.h:604](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L604) · [lfs.h:608](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_fbd86351756b9f08).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_sync](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L608)

- [`fs\lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2990)

  Truncates the size of the file to the specified size

  **Call shape [`lfs_file_truncate`](../../docs/core_catalog/bindings/fs.lm2#L2990):**

  ```lm2
  fs\littlefs\lfs_file_truncate(input_lfs input_file input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6273)

  Source: [lfs.h:636](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L636) · [lfs.h:639](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_aaa6f67f738228e6).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_truncate](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L639)

- [`fs\lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2975)

  Write data to file

  **Call shape [`lfs_file_write`](../../docs/core_catalog/bindings/fs.lm2#L2975):**

  ```lm2
  fs\littlefs\lfs_file_write(input_lfs input_file input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6237)

  Source: [lfs.h:618](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L618) · [lfs.h:624](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_9de086690de004a7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_write](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L624)

- [`fs\lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L2656)

  Removes a file or directory

  **Call shape [`lfs_remove`](../../docs/core_catalog/bindings/fs.lm2#L2656):**

  ```lm2
  fs\littlefs\lfs_remove(input_lfs input_path)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6054)

  Source: [lfs.h:506](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L506) · [lfs.h:510](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_7e16810b5cc7fb9c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_remove](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L510)

- [`fs\lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2701)

  Removes a custom attribute

  **Call shape [`lfs_removeattr`](../../docs/core_catalog/bindings/fs.lm2#L2701):**

  ```lm2
  fs\littlefs\lfs_removeattr(input_lfs input_path input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6134)

  Source: [lfs.h:557](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L557) · [lfs.h:562](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_605604dc0f4d5f20).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_removeattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L562)

- [`fs\lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L2671)

  Rename or move a file or directory

  **Call shape [`lfs_rename`](../../docs/core_catalog/bindings/fs.lm2#L2671):**

  ```lm2
  fs\littlefs\lfs_rename(input_lfs input_oldpath input_newpath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6070)

  Source: [lfs.h:514](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L514) · [lfs.h:520](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_165f07a9105c62e7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_rename](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L520)

<a id="purpose-metadata"></a>
## File attributes, permissions and metadata

Metadata describes file size, type, permissions and timestamps. Locks control shared access, while buffer information applies to an open handle.

| Arguments | Meaning and use |
| --- | --- |
| `lfs`, `fs`, `thefile`, `file`, `fh`, `storage` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `path`, `filepath`, `fname`, `name` | An object path; old/new or from/to distinguishes move/copy source and destination. |
| `finfo`, `fno`, `meta`, `wanted`, `timeout`, `buffer`, `size`, `info` | File metadata/attributes and requested-field mask; mtime sets modification time, and total/used receives storage capacity/usage. |

- [`fs\GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3680)

  Query the size of a file within a storage container.

  **Result:** true if the file could be queried or false on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetStorageFileSize`](../../docs/core_catalog/bindings/fs.lm2#L3680):**

  ```lm2
  fs\sdl\GetStorageFileSize(input_storage input_path input_length)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [SDL_storage.c:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Fstorage%2FSDL_storage.c&lang=en#line-227)

  Source: [SDL_storage.h:467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L467) · [SDL_storage.h:481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sdl3/include/SDL3/SDL_storage.h#L481)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_12abf134a1feb7ab).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Documentation: SDL_GetStorageFileSize](https://wiki.libsdl.org/SDL3/SDL_GetStorageFileSize) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`fs\SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4159)

  Gets file status by filehandle

  **Call shape [`SPIFFS_fstat`](../../docs/core_catalog/bindings/fs.lm2#L4159):**

  ```lm2
  fs\spiffs\SPIFFS_fstat(input_fs input_fh input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-817)

  Source: [spiffs.h:516](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L516) · [spiffs.h:522](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L522)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_5234e69ce0b9efd2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_fstat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L522)

- [`fs\SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4091)

  Updates file's metadata

  **Call shape [`SPIFFS_fupdate_meta`](../../docs/core_catalog/bindings/fs.lm2#L4091):**

  ```lm2
  fs\spiffs\SPIFFS_fupdate_meta(input_fs input_fh input_meta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1011](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1011)

  Source: [spiffs.h:555](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L555) · [spiffs.h:561](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L561)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_460b0907e5239997).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_fupdate_meta](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L561)

- [`fs\SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4009)

  Returns number of total bytes available and number of used bytes. This is an estimation, and depends on if there a many files with little data or few files with much data. NB: If used number of bytes exceeds total bytes, a SPIFFS_check should run. This indicates a power loss in midst of things. In worst case (repeated powerlosses in mending or gc) you might have to delete some files.

  **Call shape [`SPIFFS_info`](../../docs/core_catalog/bindings/fs.lm2#L4009):**

  ```lm2
  fs\spiffs\SPIFFS_info(input_fs input_total input_used)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1174)

  Source: [spiffs.h:607](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L607) · [spiffs.h:619](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L619)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_2736da3112d6b159).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_info](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L619)

- [`fs\SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L3909)

  Gets file status by path

  **Call shape [`SPIFFS_stat`](../../docs/core_catalog/bindings/fs.lm2#L3909):**

  ```lm2
  fs\spiffs\SPIFFS_stat(input_fs input_path input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-795)

  Source: [spiffs.h:508](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L508) · [spiffs.h:514](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L514)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_3e398e7ee15d5ca2).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_stat](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L514)

- [`fs\SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L3877)

  Updates file's metadata

  **Call shape [`SPIFFS_update_meta`](../../docs/core_catalog/bindings/fs.lm2#L3877):**

  ```lm2
  fs\spiffs\SPIFFS_update_meta(input_fs input_name input_meta)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:971](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-971)

  Source: [spiffs.h:547](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L547) · [spiffs.h:553](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L553)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_ecabda1cb65f9601).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_update_meta](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L553)

- [`fs\file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L1090)

  Get the size of any buffer for the specified apr file handle

  **Call shape [`apr_file_buffer_size_get`](../../docs/core_catalog/bindings/fs.lm2#L1090):**

  ```lm2
  fs\apr\file_buffer_size_get(input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [os2/buffer.c:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fbuffer.c&lang=en#line-56) · [unix/buffer.c:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fbuffer.c&lang=en#line-57) · [win32/buffer.c:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fbuffer.c&lang=en#line-62)

  Source: [apr_file_io.h:670](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L670) · [apr_file_io.h:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L674)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_2e8365ad0dce8f9f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L683)

  get the specified file's stats.

  **Call shape [`apr_file_info_get`](../../docs/core_catalog/bindings/fs.lm2#L683):**

  ```lm2
  fs\apr\file_info_get(input_finfo input_wanted input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/filestat.c:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-107) · [os2/filestat.c:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-89) · [unix/filestat.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-151) · [win32/filestat.c:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-486)

  Source: [apr_file_io.h:924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L924) · [apr_file_io.h:930](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L930)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_52bf3629dbf4a40b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_lock`](../../docs/core_catalog/bindings/fs.lm2#L522)

  Establish a lock on the specified, open file. The lock may be advisory or mandatory, at the discretion of the platform. The lock applies to the file as a whole, rather than a specific range. Locks are established on a per-thread/process basis; a second lock by the same thread will not block.

  **Call shape [`apr_file_lock`](../../docs/core_catalog/bindings/fs.lm2#L522):**

  ```lm2
  fs\apr\file_lock(input_thefile input_type)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/flock.c:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fflock.c&lang=en#line-21) · [os2/flock.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fflock.c&lang=en#line-19) · [unix/flock.c:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fflock.c&lang=en#line-26) · [win32/flock.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fflock.c&lang=en#line-19)

  Source: [apr_file_io.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L789) · [apr_file_io.h:798](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L798)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_a143e04bc1047cbc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L286)

  Set the mtime of the specified file.

  **Call shape [`apr_file_mtime_set`](../../docs/core_catalog/bindings/fs.lm2#L286):**

  ```lm2
  fs\apr\file_mtime_set(input_fname input_mtime input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/filestat.c:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-376) · [os2/filestat.c:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-225) · [unix/filestat.c:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-240) · [win32/filestat.c:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-868)

  Source: [apr_file_io.h:883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L883) · [apr_file_io.h:891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L891)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bdefca3781d3a09d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L606)

  Get the timeout value for a pipe or manipulate the blocking state.

  **Call shape [`apr_file_pipe_timeout_get`](../../docs/core_catalog/bindings/fs.lm2#L606):**

  ```lm2
  fs\apr\file_pipe_timeout_get(input_thepipe input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/pipe.c:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-90) · [os2/pipe.c:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-197) · [unix/pipe.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-127) · [win32/pipe.c:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-58)

  Source: [apr_file_io.h:770](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L770) · [apr_file_io.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L775)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_12df88ef2f19ba88).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L440)

  Set the timeout value for a pipe or manipulate the blocking state.

  **Call shape [`apr_file_pipe_timeout_set`](../../docs/core_catalog/bindings/fs.lm2#L440):**

  ```lm2
  fs\apr\file_pipe_timeout_set(input_thepipe input_timeout)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/pipe.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fpipe.c&lang=en#line-71) · [os2/pipe.c:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fpipe.c&lang=en#line-174) · [unix/pipe.c:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fpipe.c&lang=en#line-108) · [win32/pipe.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fpipe.c&lang=en#line-38)

  Source: [apr_file_io.h:778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L778) · [apr_file_io.h:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L784)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_dab7da466f853bde).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L1118)

  Remove any outstanding locks on the file.

  **Call shape [`apr_file_unlock`](../../docs/core_catalog/bindings/fs.lm2#L1118):**

  ```lm2
  fs\apr\file_unlock(input_thefile)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/flock.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Fflock.c&lang=en#line-33) · [os2/flock.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Fflock.c&lang=en#line-30) · [unix/flock.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Fflock.c&lang=en#line-85) · [win32/flock.c:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Fflock.c&lang=en#line-65)

  Source: [apr_file_io.h:800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L800) · [apr_file_io.h:804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_io.h#L804)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_bb8e3cd0d573fbdb).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\stat`](../../docs/core_catalog/bindings/fs.lm2#L701)

  get the specified file's stats. The file is specified by filename, instead of using a pre-opened file.

  **Call shape [`apr_stat`](../../docs/core_catalog/bindings/fs.lm2#L701):**

  ```lm2
  fs\apr\stat(input_finfo input_fname input_wanted input_pool)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation — source variants:** [netware/filestat.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fnetware%2Ffilestat.c&lang=en#line-313) · [os2/filestat.c:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fos2%2Ffilestat.c&lang=en#line-134) · [unix/filestat.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Funix%2Ffilestat.c&lang=en#line-284) · [win32/filestat.c:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fapr%2Ffile_io%2Fwin32%2Ffilestat.c&lang=en#line-573)

  Source: [apr_file_info.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L215) · [apr_file_info.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/apr/include/apr_file_info.h#L229)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_apr.md#method-capi_87070d34a5343c60).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Apache Portable Runtime](https://en.wikipedia.org/wiki/Apache_Portable_Runtime) · [Repository: apr](https://svn.apache.org/repos/asf/apr/apr/)

- [`fs\f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1772)

  Change attribute of a file/dir

  **Call shape [`f_chmod`](../../docs/core_catalog/bindings/fs.lm2#L1772):**

  ```lm2
  fs\fatfs\f_chmod(input_path input_attr input_mask)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5390)

  Source: [ff.h:339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L339) · [ff.c:5392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5392)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_cede3b1efc930057).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1813)

  Get file status

  **Call shape [`f_stat`](../../docs/core_catalog/bindings/fs.lm2#L1813):**

  ```lm2
  fs\fatfs\f_stat(input_path input_fno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:4907](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-4907)

  Source: [ff.h:338](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L338) · [ff.c:4909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L4909)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_04909a77c6946780).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1841)

  Change timestamp of a file/dir

  **Call shape [`f_utime`](../../docs/core_catalog/bindings/fs.lm2#L1841):**

  ```lm2
  fs\fatfs\f_utime(input_path input_fno)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ff.c:5439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fff.c&lang=en#line-5439)

  Source: [ff.h:340](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L340) · [ff.c:5441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.c#L5441)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_423a51211db1ed86).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2083)

  Should these have different na,es as they do not take in a gbFile * ???

  **Call shape [`gb_file_exists`](../../docs/core_catalog/bindings/fs.lm2#L2083):**

  ```lm2
  fs\gb\file_exists(input_filepath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:7853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7853) · [gb.h:7901](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7901)

  Source: [gb.h:2056](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2056) · [gb.h:2057](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_3a32827dc94ed59b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_exists](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2057)

- [`fs\file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2092)

  **Call shape [`gb_file_last_write_time`](../../docs/core_catalog/bindings/fs.lm2#L2092):**

  ```lm2
  fs\gb\file_last_write_time(input_filepath)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:7909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7909) · [gb.h:7986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7986)

  Source: [gb.h:2058](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_b14ce91ae27718ea).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_last_write_time](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2058)

- [`fs\file_size`](../../docs/core_catalog/bindings/fs.lm2#L2470)

  **Call shape [`gb_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2470):**

  ```lm2
  fs\gb\file_size(input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header — source variants:** [gb.h:7835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7835) · [gb.h:7885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fgb%2Fgb.h&lang=en#line-7885)

  Source: [gb.h:2037](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)

  [Full method reference](../../docs/core_catalog/bindings/help/bundles_extra_gb.md#method-capi_a7fae2b54f384058).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: C standard library](https://en.wikipedia.org/wiki/C_standard_library) · [Repository: gb: gb_file_size](https://github.com/gingerBill/gb/blob/52a3a542ef6d398d541d5083aa878598189425ef/gb.h#L2037)

- [`fs\get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1868)

  RTC function (provided by user)

  **Call shape [`get_fattime`](../../docs/core_catalog/bindings/fs.lm2#L1868):**

  ```lm2
  fs\fatfs\get_fattime()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [ff.h:376](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L376) · [ff.h:378](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L378)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_6ece739b2b358b5c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2915)

  Return the size of the file

  **Call shape [`lfs_file_size`](../../docs/core_catalog/bindings/fs.lm2#L2915):**

  ```lm2
  fs\littlefs\lfs_file_size(input_lfs input_file)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6319)

  Source: [lfs.h:654](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L654) · [lfs.h:658](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_184f71b945ba3346).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_file_size](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L658)

- [`fs\lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L3095)

  Finds the current size of the filesystem

  **Call shape [`lfs_fs_size`](../../docs/core_catalog/bindings/fs.lm2#L3095):**

  ```lm2
  fs\littlefs\lfs_fs_size(input_lfs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6451)

  Source: [lfs.h:719](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L719) · [lfs.h:725](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_2b2c64b0a60be730).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_size](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L725)

- [`fs\lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3037)

  Filesystem-level filesystem operations

  **Call shape [`lfs_fs_stat`](../../docs/core_catalog/bindings/fs.lm2#L3037):**

  ```lm2
  fs\littlefs\lfs_fs_stat(input_lfs input_fsinfo)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6437)

  Source: [lfs.h:711](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L711) · [lfs.h:717](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_d3841decb195e8a7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fs_stat](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L717)

- [`fs\lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2739)

  Get a custom attribute

  **Call shape [`lfs_getattr`](../../docs/core_catalog/bindings/fs.lm2#L2739):**

  ```lm2
  fs\littlefs\lfs_getattr(input_lfs input_path input_type input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6099](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6099)

  Source: [lfs.h:529](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L529) · [lfs.h:541](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_980354c31342d150).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_getattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L541)

- [`fs\lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2720)

  Set custom attributes

  **Call shape [`lfs_setattr`](../../docs/core_catalog/bindings/fs.lm2#L2720):**

  ```lm2
  fs\littlefs\lfs_setattr(input_lfs input_path input_type input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6116)

  Source: [lfs.h:545](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L545) · [lfs.h:552](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_9c2b2494b2cf7a90).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_setattr](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L552)

- [`fs\lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L2686)

  Find info about a file or directory

  **Call shape [`lfs_stat`](../../docs/core_catalog/bindings/fs.lm2#L2686):**

  ```lm2
  fs\littlefs\lfs_stat(input_lfs input_path input_info)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs.c:6085](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs.c&lang=en#line-6085)

  Source: [lfs.h:523](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L523) · [lfs.h:527](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_627816752992aa9c).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_stat](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs.h#L527)

<a id="purpose-support"></a>
## Buffers, memory and conversions

Helpers size descriptor and cache memory, map indexes to bytes and inspect errors. Buffer capacity and processed byte count remain separate values.

| Arguments | Meaning and use |
| --- | --- |
| `fs`, `fh` | A filesystem, storage object or open file/directory. Continue using the handle with the API that opened it. |
| `a`, `b`, `cp`, `uni`, `alignment`, `size`, `oem`, `num_pages` | Support-memory size/alignment, page map and byte range, or a code-page character to convert. CRC takes bytes and prior checksum state. |

- [`fs\SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4299)

  Returns number of bytes needed for the cache buffer given amount of cache pages.

  **Call shape [`SPIFFS_buffer_bytes_for_cache`](../../docs/core_catalog/bindings/fs.lm2#L4299):**

  ```lm2
  fs\spiffs\SPIFFS_buffer_bytes_for_cache(input_fs input_num_pages)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-20)

  Source: [spiffs.h:811](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L811) · [spiffs.h:815](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L815)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_987d276ada44983a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_buffer_bytes_for_cache](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L815)

- [`fs\SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4287)

  Returns number of bytes needed for the filedescriptor buffer given amount of file descriptors.

  **Call shape [`SPIFFS_buffer_bytes_for_filedescs`](../../docs/core_catalog/bindings/fs.lm2#L4287):**

  ```lm2
  fs\spiffs\SPIFFS_buffer_bytes_for_filedescs(input_fs input_num_descs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-16)

  Source: [spiffs.h:804](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L804) · [spiffs.h:808](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L808)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_cbd45b4bc8c53f12).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Computer file](https://en.wikipedia.org/wiki/Computer_file) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_buffer_bytes_for_filedescs](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L808)

- [`fs\SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4260)

  Utility function to get number of spiffs_page_ix entries a map buffer must contain on order to map given amount of file data in bytes. See function SPIFFS_ix_map and SPIFFS_ix_map_entries_to_bytes.

  **Result:** needed number of elements in a spiffs_page_ix array needed to
  map given amount of bytes in a file

  **Call shape [`SPIFFS_bytes_to_ix_map_entries`](../../docs/core_catalog/bindings/fs.lm2#L4260):**

  ```lm2
  fs\spiffs\SPIFFS_bytes_to_ix_map_entries(input_fs input_bytes)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1416)

  Source: [spiffs.h:770](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L770) · [spiffs.h:779](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L779)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_faad740fc7c28d8f).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_bytes_to_ix_map_entries](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L779)

- [`fs\SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4362)

  Clears last error.

  **Call shape [`SPIFFS_clearerr`](../../docs/core_catalog/bindings/fs.lm2#L4362):**

  ```lm2
  fs\spiffs\SPIFFS_clearerr(input_fs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-179)

  Source: [spiffs.h:570](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L570) · [spiffs.h:574](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L574)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_cbb5602700c22c54).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_clearerr](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L574)

- [`fs\SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4331)

  Returns last error of last file operation.

  **Call shape [`SPIFFS_errno`](../../docs/core_catalog/bindings/fs.lm2#L4331):**

  ```lm2
  fs\spiffs\SPIFFS_errno(input_fs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-175)

  Source: [spiffs.h:564](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L564) · [spiffs.h:568](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L568)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_064dc8b54420982e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_errno](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L568)

- [`fs\SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4144)

  Maps the first level index lookup to a given memory map. This will make reading big files faster, as the memory map will be used for looking up data pages instead of searching for the indices on the physical medium. When mapping, all affected indicies are found and the information is copied to the array. Whole file or only parts of it may be mapped. The index map will cover file contents from argument offset until and including arguments (offset+len). It is valid to map a longer range than the current file size. The map will then be populated when the file grows. On garbage collections and file data page movements, the map array will be automatically updated. Do not tamper with the map array, as this contains the references to the data pages. Modifying it from outside will corrupt any future readings using this file descriptor. The map will no longer be used when the file descriptor closed or the file is unmapped. This can be useful to get faster and more deterministic timing when reading large files, or when seeking and reading a lot within a file.

  **Call shape [`SPIFFS_ix_map`](../../docs/core_catalog/bindings/fs.lm2#L4144):**

  ```lm2
  fs\spiffs\SPIFFS_ix_map(input_fs input_fh input_map input_offset input_len input_map_buf)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1296)

  Source: [spiffs.h:718](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L718) · [spiffs.h:745](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L745)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_e299f66c1cbf6e30).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ix_map](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L745)

- [`fs\SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4275)

  Utility function to amount of file data bytes that can be mapped when mapping a file with buffer having given number of spiffs_page_ix entries. See function SPIFFS_ix_map and SPIFFS_bytes_to_ix_map_entries.

  **Result:** amount of file data in bytes that can be mapped given a map
  buffer having given amount of spiffs_page_ix entries

  **Call shape [`SPIFFS_ix_map_entries_to_bytes`](../../docs/core_catalog/bindings/fs.lm2#L4275):**

  ```lm2
  fs\spiffs\SPIFFS_ix_map_entries_to_bytes(input_fs input_map_page_ix_entries)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1422)

  Source: [spiffs.h:781](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L781) · [spiffs.h:790](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L790)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_fd36db41e0b707f7).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ix_map_entries_to_bytes](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L790)

- [`fs\SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4210)

  Moves the offset for the index map given in function SPIFFS_ix_map. Parts or all of the map buffer will repopulated.

  **Call shape [`SPIFFS_ix_remap`](../../docs/core_catalog/bindings/fs.lm2#L4210):**

  ```lm2
  fs\spiffs\SPIFFS_ix_remap(input_fs input_fh input_offs)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1353)

  Source: [spiffs.h:761](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L761) · [spiffs.h:768](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L768)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_9164d3b0c2a61b3a).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ix_remap](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L768)

- [`fs\SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4053)

  Unmaps the index lookup from this filehandle. All future readings will proceed as normal, requiring reading of the first level indices from physical media. The map and map buffer given in function SPIFFS_ix_map will no longer be referenced by spiffs. It is not strictly necessary to unmap a file before closing it, as closing a file will automatically unmap it.

  **Call shape [`SPIFFS_ix_unmap`](../../docs/core_catalog/bindings/fs.lm2#L4053):**

  ```lm2
  fs\spiffs\SPIFFS_ix_unmap(input_fs input_fh)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [spiffs_hydrogen.c:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fspiffs%2Fsrc%2Fspiffs_hydrogen.c&lang=en#line-1330)

  Source: [spiffs.h:748](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L748) · [spiffs.h:759](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L759)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_spiffs.md#method-capi_0a84ba82c555a96d).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: spiffs: SPIFFS_ix_unmap](https://github.com/pellepl/spiffs/blob/3a4cf8ba5ed241867fdaeb6291bef17d2960d689/src/spiffs.h#L759)

- [`fs\ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1393)

  Allocate memory block

  **Call shape [`ff_memalloc`](../../docs/core_catalog/bindings/fs.lm2#L1393):**

  ```lm2
  fs\fatfs\ff_memalloc(input_msize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffsystem.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-17)

  Source: [ff.h:394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L394) · [ffsystem.c:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L18)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_16f5f86e9828ccbc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1878)

  Free memory block

  **Call shape [`ff_memfree`](../../docs/core_catalog/bindings/fs.lm2#L1878):**

  ```lm2
  fs\fatfs\ff_memfree(input_mblock)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffsystem.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-25)

  Source: [ff.h:395](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L395) · [ffsystem.c:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L26)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_db041e9eb754e70b).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1495)

  Create a sync object

  **Call shape [`ff_mutex_create`](../../docs/core_catalog/bindings/fs.lm2#L1495):**

  ```lm2
  fs\fatfs\ff_mutex_create(input_vol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffsystem.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-79)

  Source: [ff.h:398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L398) · [ffsystem.c:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L80)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_70763e2c8a569165).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1510)

  Delete a sync object

  **Call shape [`ff_mutex_delete`](../../docs/core_catalog/bindings/fs.lm2#L1510):**

  ```lm2
  fs\fatfs\ff_mutex_delete(input_vol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffsystem.c:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-120)

  Source: [ff.h:399](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L399) · [ffsystem.c:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_20112cada1e07768).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1516)

  Unlock sync object

  **Call shape [`ff_mutex_give`](../../docs/core_catalog/bindings/fs.lm2#L1516):**

  ```lm2
  fs\fatfs\ff_mutex_give(input_vol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffsystem.c:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-185)

  Source: [ff.h:401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L401) · [ffsystem.c:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L186)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_c9bc79d5ae9498a9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1501)

  Lock sync object

  **Call shape [`ff_mutex_take`](../../docs/core_catalog/bindings/fs.lm2#L1501):**

  ```lm2
  fs\fatfs\ff_mutex_take(input_vol)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffsystem.c:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffsystem.c&lang=en#line-152)

  Source: [ff.h:400](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L400) · [ffsystem.c:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffsystem.c#L153)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_399423854342c596).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1570)

  LFN support functions (defined in ffunicode.c)

  **Call shape [`ff_oem2uni`](../../docs/core_catalog/bindings/fs.lm2#L1570):**

  ```lm2
  fs\fatfs\ff_oem2uni(input_oem input_cp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffunicode.c:10758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10758)

  Source: [ff.h:382](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L382) · [ff.h:385](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L385)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_a0eb8380a2094c06).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1544)

  Unicode to OEM code conversion

  **Call shape [`ff_uni2oem`](../../docs/core_catalog/bindings/fs.lm2#L1544):**

  ```lm2
  fs\fatfs\ff_uni2oem(input_uni input_cp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffunicode.c:10735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10735)

  Source: [ff.h:386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L386) · [ffunicode.c:10737](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10737)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_97db878b74e3c424).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1302)

  Unicode upper-case conversion

  **Call shape [`ff_wtoupper`](../../docs/core_catalog/bindings/fs.lm2#L1302):**

  ```lm2
  fs\fatfs\ff_wtoupper(input_uni)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [ffunicode.c:10780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ffatfs%2Fsource%2Fffunicode.c&lang=en#line-10780)

  Source: [ff.h:387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ff.h#L387) · [ffunicode.c:10781](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/fatfs/source/ffunicode.c#L10781)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_fatfs.md#method-capi_234f37c346faef77).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: File Allocation Table](https://en.wikipedia.org/wiki/File_Allocation_Table) · [Author's source: fatfs](https://elm-chan.org/fsw/ff/)

- [`fs\lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3183)

  Align to nearest multiple of a size

  **Call shape [`lfs_aligndown`](../../docs/core_catalog/bindings/fs.lm2#L3183):**

  ```lm2
  fs\littlefs\lfs_aligndown(input_a input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-135)

  Source: [lfs_util.h:134](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L134) · [lfs_util.h:135](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_c67498f5d593b974).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_aligndown](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L135)

- [`fs\lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3189)

  **Call shape [`lfs_alignup`](../../docs/core_catalog/bindings/fs.lm2#L3189):**

  ```lm2
  fs\littlefs\lfs_alignup(input_a input_alignment)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-139)

  Source: [lfs_util.h:139](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_736ce293ff8efd3e).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_alignup](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L139)

- [`fs\lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L3052)

  Software CRC implementation with small lookup table

  **Call shape [`lfs_crc`](../../docs/core_catalog/bindings/fs.lm2#L3052):**

  ```lm2
  fs\littlefs\lfs_crc(input_crc input_buffer input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **C implementation:** [lfs_util.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.c&lang=en#line-17)

  **Implementation in header:** [lfs_util.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-234)

  Source: [lfs_util.c:16](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.c#L16) · [lfs_util.h:238](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_f288d7d026fe4d39).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_crc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L238)

- [`fs\lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3137)

  Count the number of trailing binary zeros in a lfs_ctz(0) may be undefined

  **Call shape [`lfs_ctz`](../../docs/core_catalog/bindings/fs.lm2#L3137):**

  ```lm2
  fs\littlefs\lfs_ctz(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-161)

  Source: [lfs_util.h:159](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L159) · [lfs_util.h:161](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_2d0092af553b87ec).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_ctz](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L161)

- [`fs\lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3062)

  Deallocate memory, only used if buffers are not provided to littlefs

  **Call shape [`lfs_free`](../../docs/core_catalog/bindings/fs.lm2#L3062):**

  ```lm2
  fs\littlefs\lfs_free(input_p)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-257)

  Source: [lfs_util.h:256](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L256) · [lfs_util.h:257](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_9cca701c6004bf99).

  **Further reading:** [DevDocs: free (related C operation)](https://devdocs.io/c/memory/free) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_free](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L257)

- [`fs\lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3143)

  Convert between 32-bit big-endian and native order

  **Call shape [`lfs_frombe32`](../../docs/core_catalog/bindings/fs.lm2#L3143):**

  ```lm2
  fs\littlefs\lfs_frombe32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-210)

  Source: [lfs_util.h:209](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L209) · [lfs_util.h:210](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_bd152e8b78fa2fcd).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_frombe32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L210)

- [`fs\lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3149)

  Convert between 32-bit little-endian and native order

  **Call shape [`lfs_fromle32`](../../docs/core_catalog/bindings/fs.lm2#L3149):**

  ```lm2
  fs\littlefs\lfs_fromle32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-187)

  Source: [lfs_util.h:186](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L186) · [lfs_util.h:187](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_58291d026c5bef02).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_fromle32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L187)

- [`fs\lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3106)

  Allocate memory, only used if buffers are not provided to littlefs

  **Call shape [`lfs_malloc`](../../docs/core_catalog/bindings/fs.lm2#L3106):**

  ```lm2
  fs\littlefs\lfs_malloc(input_size)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-245)

  Source: [lfs_util.h:241](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L241) · [lfs_util.h:245](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_e625f27624dd60c8).

  **Further reading:** [DevDocs: malloc (related C operation)](https://devdocs.io/c/memory/malloc) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_malloc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L245)

- [`fs\lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3202)

  Builtin functions, these may be replaced by more efficient toolchain-specific implementations. LFS_NO_INTRINSICS falls back to a more expensive basic C implementation for debugging purposes

  **Call shape [`lfs_max`](../../docs/core_catalog/bindings/fs.lm2#L3202):**

  ```lm2
  fs\littlefs\lfs_max(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-126)

  Source: [lfs_util.h:121](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L121) · [lfs_util.h:126](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_685b4aac2078dfa0).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_max](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L126)

- [`fs\lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3208)

  **Call shape [`lfs_min`](../../docs/core_catalog/bindings/fs.lm2#L3208):**

  ```lm2
  fs\littlefs\lfs_min(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-130)

  Source: [lfs_util.h:130](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_2f4bbe1e1dcf2f49).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_min](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L130)

- [`fs\lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3155)

  Find the smallest power of 2 greater than or equal to a

  **Call shape [`lfs_npw2`](../../docs/core_catalog/bindings/fs.lm2#L3155):**

  ```lm2
  fs\littlefs\lfs_npw2(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-144)

  Source: [lfs_util.h:143](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L143) · [lfs_util.h:144](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_3476f2a76bf94a23).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_npw2](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L144)

- [`fs\lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3161)

  Count the number of binary ones in a

  **Call shape [`lfs_popc`](../../docs/core_catalog/bindings/fs.lm2#L3161):**

  ```lm2
  fs\littlefs\lfs_popc(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-170)

  Source: [lfs_util.h:169](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L169) · [lfs_util.h:170](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_809c15c037b7bbfc).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_popc](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L170)

- [`fs\lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3220)

  Find the sequence comparison of a and b, this is the distance between a and b ignoring overflow

  **Call shape [`lfs_scmp`](../../docs/core_catalog/bindings/fs.lm2#L3220):**

  ```lm2
  fs\littlefs\lfs_scmp(input_a input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-182)

  Source: [lfs_util.h:180](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L180) · [lfs_util.h:182](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_6e6913024e7ed885).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_scmp](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L182)

- [`fs\lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3166)

  **Call shape [`lfs_tobe32`](../../docs/core_catalog/bindings/fs.lm2#L3166):**

  ```lm2
  fs\littlefs\lfs_tobe32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-228)

  Source: [lfs_util.h:228](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_c2e9f788e7390168).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_tobe32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L228)

- [`fs\lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3171)

  **Call shape [`lfs_tole32`](../../docs/core_catalog/bindings/fs.lm2#L3171):**

  ```lm2
  fs\littlefs\lfs_tole32(input_a)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  **Implementation in header:** [lfs_util.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flittlefs%2Flfs_util.h&lang=en#line-205)

  Source: [lfs_util.h:205](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)

  [Full method reference](../../docs/core_catalog/bindings/help/storage_extra_littlefs.md#method-capi_df9ba43deda98c35).

  **Further reading:** [DevDocs: File input/output (related C reference)](https://devdocs.io/c/io) · [Wikipedia: Flash file system](https://en.wikipedia.org/wiki/Flash_file_system) · [Wikipedia: File system](https://en.wikipedia.org/wiki/File_system) · [Repository: littlefs: lfs_tole32](https://github.com/littlefs-project/littlefs/blob/6cb4e86540eca0d9ba62500a298385c9d863c8be/lfs_util.h#L205)

<a id="example-capi_f288d7d026fe4d39"></a>
### Call template: `fs\lfs_crc`

Update a CRC initialized to 0xffffffff with ASCII 123456789; retain the uncomplemented accumulator.

The caller supplies the initialized DATA described below. This template uses existing native resources and buffers, kept alive for the call.

```lm2
Examples:
    usage:
        uint32_t: crc
        const_void_ptr: buffer
        size_t: size
        return: uint32_t
        run:
            return: fs\lfs_crc(crc buffer size)
```

Native inputs of this example:

| Argument | Value and meaning |
| --- | --- |
| `crc` | `4294967295` — Initial unsigned 32-bit CRC state. |
| `buffer` | A readable contiguous buffer containing the nine ASCII digits 123456789. |
| `size` | `9` — Number of input bytes. |

Conditions of this example:

- Use the retained default lfs_crc implementation, or an admitted LFS_CRC override that satisfies the same contract.
- The input buffer is read-only and is not retained. This calculation performs no filesystem I/O.

The check expects the native result: `873187033`.

[LMX example](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2#L58) · [LMX test](../../docs/core_catalog/bindings/storage_extra_littlefs.help.lm2#L73)

Test execution status: `NOT_RUN`.
