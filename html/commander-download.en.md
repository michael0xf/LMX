# LMX Commander in a terminal or window

Open two folders side by side, copy a file or invite someone to work on a document with you. Native builds of Commander run LMX files without an external compiler, Python, Node.js or a browser. If your project needs a C compiler or Python, pick an available version and confirm. The [automatic installer in LMX](verify-downloads.en.md#installer) takes care of the rest.

In graphical release 233-r38 for Android, Linux, Windows x64 and Macs with Apple silicon or Intel processors, a normal window defaults to 80 columns. Fullscreen and maximized windows use the entire available width. If fewer than 80 columns fit, the canvas extends to 80 columns or 1.9 times the window width, whichever comes first. Switching focus scrolls smoothly to the selected pane. The ⇄ key moves the keyboard and focus together. The filename at the bottom travels between the icon and the size, showing the end first and then the beginning.

## Download and start

Linux (x86-64, ARM64), Windows x64, macOS arm64 and Intel, Android and Linux RISC-V 64 have four editions. **Full** opens Commander in a window and **Full Terminal** opens it in a terminal. [Compact and Compact Terminal](read.html?doc=language&lang=en#compact) provide the language library with the loader, libcurl, their dependencies and adapters. The windowed client displays the library check result. The terminal client exposes loader commands. A separate [LMX Embedded SDK](verify-downloads.en.md#abi1) is available for development.

1. [Choose the full build](https://michael0xf.github.io/LMX/html/index.html?lang=en#downloads) for your system. The standard windowed builds for Linux (x86-64, ARM64), Windows x64 and macOS also support the terminal. The separate `LMX-Terminal-*.zip` archive opens Commander in the current terminal without window libraries. For [FreeDOS](#freedos), choose graphics or text mode.
2. [Verify the ZIP or APK checksum](https://michael0xf.github.io/LMX/html/read.html?doc=html/verify-downloads.en.md&lang=en#commander). Extract each ZIP in full into a separate writable directory.
3. On **Linux (x86-64, ARM64), Windows x64 and macOS**, open a terminal in the `LMX` folder. For the windowed macOS build, open a terminal beside `LMX Commander.app`.

**Windowed archive**

- **Linux (x86-64, ARM64) and macOS (arm64 and Intel).** Run `./lmx check`. Use `./lmx` for a window or `./lmx terminal` for the terminal. On macOS you can also open `LMX Commander.app`.
- **Windows x64.** Run `.\lmx.exe check` in PowerShell. Use `.\lmx.exe` for a window or `.\lmx.exe terminal` for the terminal.

**Standalone Terminal archive**

- **Linux (x86-64, ARM64) and macOS (arm64 and Intel).** Run `./lmx check`, then `./lmx`.
- **Windows x64.** In PowerShell, run `.\lmx.exe check`, then `.\lmx.exe`.

These desktop Terminal archives include the module loader, shared document service, SQLite and clients for MySQL, PostgreSQL and MongoDB.

Full includes the ABI 1 library in `abi/`. On Linux x86-64 the library requires glibc and Commander uses musl. On Linux ARM64 both the library and Commander require glibc.


The kernel creates the initial graph. LMX files extend it and contain inline `test` declarations. Keep them with the native code. Compact starts with the loader and an initial set of modules. Full also includes LMX Commander, applications and libraries for the target platform. LMX Commander is the language shell.

Full and Compact for Linux, Windows x64 and macOS include the complete kernel sources, build recipes and tests in `core/src/`. The translator is in `LMX-Tool/`. Full includes precompiled C libraries for the target in `abi/full/`. Headers and examples for other languages are in the [SDK](read.html?doc=language&lang=en#compact-sdk) and the [repository](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api). Use the loader to install a C compiler and Python independently.

### Verify a rebuild from Full

In Compact and Full, open the folder containing `core` and `LMX-Tool` and run `./LMX-Tool/rebuild /path/to/gcc`, or `LMX-Tool\rebuild.exe C:\path\to\gcc.exe` on Windows. On macOS use Clang and install the Apple SDK. This LMX program translates the kernel to C, calls the compiler, runs the new translator and compares the graphs. Look in `rebuilt/` for the result. Rebuilding the kernel does not require Python.

On Alpine or Termux pass `install-cc` or `install-python` to `rebuild` to install the selected tool through the system package manager. On Android extract the exported ZIP into your Termux home, select your ABI under `LMX-Tool/` and make `rebuild`, `lmx` and `check` executable.

Both APKs include LMX files under `assets/core/`. The kernel sources, build recipes and tests are in `assets/core/src/`. Long-press the app icon and choose **Save sources** to export them with the translator and graphs. Commander exports its working graph and preserves local edits on upgrade.

**Android and Linux RISC-V**

- **Android graphical app.** Install `LMX-233-r38-android.apk` for Commander or `LMX-Compact-233-r38-android.apk` to check the library and download modules. Both APKs support arm64-v8a and x86_64.
- **Android Terminal.** Choose one of four ZIPs for Android 11 or later by edition (Full or Compact) and architecture (arm64 or x86-64). Extract it to a folder with write and execute permissions. In the Full `LMX` folder, run `chmod +x lmx_commander`, then `LMX_APP_DIR="$PWD" ./lmx_commander`. The ABI 1 library is in `abi/`. In Compact, the `lmx` client and `liblmx.so` are in the same folder. [Compact commands](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/COMPACT.md) · [Test Full with adb](https://github.com/michael0xf/LMX/blob/main/tools/embedded/android/TERMINAL.md).
- **Linux RISC-V 64 Terminal.** On RV64GC with the LP64D ABI, run `./lmx_commander` in the `LMX` folder. Commander is statically linked with musl. [QEMU test](https://github.com/michael0xf/LMX/blob/main/tools/embedded/rv64/TERMINAL.md).

The Android and RISC-V terminal builds of Commander include MySQL, PostgreSQL and MongoDB clients. Audio playback is unavailable in the terminal. On Android keep the `abi/full/` directory with the program. Keep all `.lmx` and `.sqlite` files beside `lmx_commander`.

**Experimental builds**

- **Linux RISC-V 64 musl with graphics.** Run `./lmx` in the `LMX` directory. Use an X11 or XWayland session. The ZIP includes the musl loader, SDL3, Fontconfig, FreeType and HarfBuzz. Commander uses its embedded DejaVu Sans Mono if the desktop has no monospaced font. The X11 window was tested under QEMU.
- **MIR · mir-run · Linux x86-64.** The terminal and window have separate ZIPs. In `LMX-MIR`, run `./terminal/lmx_commander` or `./window/lmx_commander`. Both include a musl loader, mir-run and XCB. They run without Bash or system glibc. The window uses an X11 or XWayland session. The ZIP includes the X11 clients, SDL3, ALSA and PulseAudio.
- **WASM · WASI · Node.js.** One ZIP for 233-r35 contains both the terminal and graphical versions of [Commander](commander.en.md). Both use the same LMX sources as the Linux builds. The sources and build recipes are in `programs/commander/`.

<a id="wasm"></a>Extract the entire ZIP and install Node.js 24. In the folder containing `commander.mjs`, run `node commander.mjs --terminal` for a terminal session or `node commander.mjs --gui` for a window. You can specify the left and right folders, for example `node commander.mjs --gui . /tmp`.

On Linux, the window requires a 24-bit X11 or XWayland display. The ZIP includes the X11 client. To use Tk, install Python 3 with Tk and set `LMX_WASI_WINDOW=tk`. The embedded shell and some file operations require Python 3. Audio playback requires `paplay`, `aplay` or `ffplay`.

The `commander.mjs` script loads either `terminal/lmx.wasm` or `window/lmx.wasm` according to the selected mode. The translator is `LMX-Tool/lmx.wasm`. Run `node LMX-Tool/lmx.mjs --check` to translate the kernel from `core/src` and compare the graph with the copy in the ZIP. To rebuild the translator, install Zig 0.17.1 and run `node LMX-Tool/rebuild.mjs`.

Run `node abi/full/run.mjs programs/services`. The LMX program gets 42 from SQLite, squares three numbers in WASM workers and compares serial and parallel KANN results. The LMX-Tool translator itself runs in one thread.

The WASM modules process audio in memory and read and write HDF5, MAT and NetCDF files. PnetCDF uses two local Node.js workers and requires no Open MPI installation. The Node.js application can provide audio output and grant access to specific programs, PostgreSQL, MariaDB, MySQL, MongoDB, Redis and SFTP downloads. See `abi/full/README.md` for examples.

Run `node abi/full/check-all.mjs` with Node.js 24. The test calls selected functions from each library in WebAssembly. For example, OpenSSL performs a TLS handshake in memory and SDL draws to a software surface. The same LMX program tests SQLite, LZ4, Zstd, miniz and cglm with both types of linkage.

The kit contains 198 static libraries and 198 dynamically loadable libraries. The individual `.a` files are in `abi/full/`. The loader in `full.mjs` selects a WebAssembly module by library and function name. See `link.json` for the available functions. Run `node abi/full/libraries.mjs --info` for a summary.

To embed LMX on Linux RISC-V, use `LMX/abi/` from the graphical or terminal build. In MIR, `LMX-Tool` and `abi/liblmx.so` run on the Linux x86-64 host. The library requires glibc. [Choose an adapter](read.html?doc=language&lang=en#embedded).

The RISC-V graphical build and both MIR builds include SQLite and clients for MySQL, PostgreSQL and MongoDB. Add `--db-clients` to the launch command to check all three clients without a server. Audio playback in a window requires a sound server or a configured ALSA device.

The MIR and RISC-V window builds use the `alsa/` directory next to the program. They read user settings from `~/.asoundrc` and `$XDG_CONFIG_HOME/alsa/asoundrc`. You can override the defaults with `ALSA_CONFIG_DIR` or `ALSA_CONFIG_PATH`. System plugins built for glibc may be incompatible with musl.

<a id="nt4"></a>
**Windows NT x86**. Each edition uses one ZIP for NT 4.0 SP6a, XP SP3 and Windows 7 SP1. The Commander panels were tested in an NT 4.0 SP6a VM. Both Full editions include 198 static libraries, the shared `lmx_full.dll` and the import library `liblmx_full.dll.a` in `LMX/abi/full/`. The new DLL and examples were tested in 32-bit processes on Windows Server 2025. See `LMX/abi/full/README.md` for test commands.

Use an i686 CPU (Pentium Pro or later) and allow 256 MiB in a VM. Choose GDI for a window or Win32 Console for a terminal. Extract each edition to a separate writable folder and start `lmx.exe`. For Full, keep `lmx.exe`, `lmx.lmx` and `lmx.sqlite` from the same ZIP together. Use GDI for the image editor. Audio is disabled. The target libraries are in `ABI/FULL/`. Update the signed module list in Compact before installing the new Full.

On **Windows NT x86**, load `lmx.dll` from Compact into a 32-bit program. See the [repository](https://github.com/michael0xf/LMX/tree/main/lmx-dev/libraries/api) for headers and examples. Run `check.exe` to test the library. Use `lmx.exe` for modules.

On Windows NT x86 and FreeDOS, `REBUILD` builds the kernel from `SRC/kernel/`. Both Full and Compact include the complete `src/` tree in `SOURCE.ZIP`, with the original filenames, build recipes and tests.

**On-demand installation in Full and Compact (FreeDOS 233-r36, Windows NT 233-r34).** On FreeDOS extract the ZIP at the drive root, for example in `C:\LMX`. Run `GET GCC` or `GET PYTHON` from the `LMX` directory. The loader checks the [signed catalogue](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/modules.v2.lmx) and the SHA-256 digest of each separate download. NT 4.0 uses MinGW GCC 4.7.2 and CPython 2.4.4. FreeDOS uses DJGPP GCC 9.3.0 and MicroPython 1.24.1. Run `PYTEST` to check the adapter on an LMX document. In an isolated VM use a [local package folder](https://github.com/michael0xf/LMX/blob/main/lmx-dev/libraries/install/TOOLS.md). The [sources and licences](https://github.com/michael0xf/LMX/releases/download/lmx-downloads/LMX-x86-tool-sources-r1.zip) are available separately.

To rebuild in either edition, install GCC and run `REBUILD` in `LMX`. On Windows NT this takes one run. On FreeDOS, reboot, return to `LMX` and run `REBUILD` again. After the second reboot, return to `LMX` and run `GCCENV` before starting `OUT\LMX`. The rebuilt kernel and graph are in `OUT/`.

In NT 4.0 Compact use `python24/` with CPython 2.4.4 x86. For FreeDOS use `ABI/MPY/` with MicroPython 1.24.1. Both adapters read and update integer fields in LMX documents. Supply the runtimes separately.

<a id="freedos"></a>
Use `ABI/LIBLMX.A` for embedding on FreeDOS. See the repository for examples.

On **FreeDOS**, `LMX.EXE` includes CWSDPMI. Extract the archive to a writable FAT drive. Keep `LMX.EXE`, `LMX.LMX` and `LMX.DB` together and run `LMX` in that directory. Use short filenames (8.3). In a virtual machine, start with 256 MiB of RAM. The first launch may take several minutes.

For viewing images and drawing, choose the graphical build (VGA 640×480 or VESA 800×600). The terminal build uses 80×25 text mode. Mouse support requires a DOS driver. Both builds support SQLite. Full includes 198 static libraries, including `liblmx_pq.a` and `libmongoc2.a`. See `ABI/FULL/FILES.TXT` for the short DOS filenames.

On Linux and Windows, `lmx` returns control to your terminal or file manager as soon as it starts the window. Closing the terminal leaves the window open. Set `LMX_KIT_FOREGROUND=1` to wait for the window to close. The `lmx terminal` command and scripts stay attached to the terminal.

Commander in **Linux Terminal x86-64** is statically linked with musl and runs without a display server or system glibc. The target is Linux 3.15 or later.

The windowed **Linux x86-64** archive includes musl and the libraries for displaying system monospace fonts. The window runs under X11 or XWayland. With `TERM=dumb`, the terminal edition prints the panels line by line.

On **macOS 11 or later**, choose the Apple silicon (arm64) or Intel (x86-64) archive. The window uses Cocoa. The Terminal archive keeps all programs in the `LMX` folder. The builds have no Apple Developer ID signature. If macOS asks for confirmation, choose Open or allow the program in System Settings → Privacy & Security.

In a Linux or Windows terminal, click **[Kbd]** in the search bar. In either the terminal or the window, press **Alt+K** to open [Klava](https://michael0xf.github.io/LMX/html/read.html?doc=keyboard&lang=en). In the window, hold **Ctrl** and press plus or minus to change the font size. **Ctrl+0** restores the original size.

Choose **F9 → Options → О программе / About** for the MIT license and author contact details.

## Commander shortcuts

Open the destination folder in one panel. Select a file in the other, press **F5**, review both paths and press **Y** to copy. To run a command in the current folder, type it and press **Enter**.

| Key | Action |
| --- | --- |
| Tab, Shift+Tab | Switch between two visible panels. With one panel, move to the next or previous control |
| Ctrl+Tab, Ctrl+Shift+Tab | Move to the next or previous control in the window |
| Alt+T | Open Processes. Select a program and press Enter |
| Shift+Fα, … | Show actions for the selected row |
| Enter | Open a folder or run the command you typed |
| F3 | View a file |
| F4 | Open the editor |
| F2 | Save in the editor |
| F5 | Copy to the other panel |
| Alt+N | Open shared Mix documents |
| Ctrl+O | Switch between the terminal and the panels |
| Esc | Cancel or leave the viewer |
| Fα | Exit Commander |

Click an image or select it and press **Enter**. The image opens in the other panel and the file list keeps focus. Choose another image the same way to update the preview. **Tab** moves between the list and the viewer. **Esc** closes the preview. **F3** opens the image and focuses the viewer immediately.

**LMX Paint in window mode.** Open an image with **F4**, press **F2** and choose a format with **Tab** or type the extension. For a multipage PDF or TIFF, first press **F3**, select a page with **PgUp** and **PgDn**, then press **F4**. Paint extracts a single embedded image from a PDF page or SVG at its original resolution. You can place a JPEG photo in a PDF and extract it again without recompression. No additional libraries are required.

<a id="applications"></a>
## Commander applications

In a window, click a panel or press **Tab** to select it. Press **Alt+Y** to open the shortcuts folder. Built-in applications open in the selected panel. Installed applications are grouped by the original location of their shortcuts.

Select **[+]** to expand a panel and its application to the full window. Select **[−]** to restore both panels. Each application has its own controls and hints.

| Menu entry | First steps |
| --- | --- |
| Таблицы (Tables) | Press **F4** on a CSV, TSV or XLSX file. Choose **Alt+Y → Таблицы** for a second view. Saving as XLSX creates a copy of the selected sheet. |
| QR-код (QR code) | Open a text file or photo. In the editor, select text and press **Alt+Q**. Press **F2** on the code side to save a PNG. |
| Переименование (Batch rename) | Mark files with **Insert**. Use **F4** for one name, **F6** to number a group, **F5** to check the plan and **F2** to review it before confirming. |
| Собрать PDF (Assemble PDF) | Mark PDFs and images. Enter a page order such as `3,1,2`. **F2** saves the document. You can preview images and inspect PDF page properties. |
| Редактор звука (Audio editor) | Open a WAV or MP3 file. Set boundaries with **F4**, view the spectrum with **F7** and save a WAV file with **F2**. Playback requires the windowed edition. |
| GPS-треки (GPS tracks) | Open GPX, CSV or TSV. **F6** switches between route, elevation and speed. **F5** transfers points to a new sheet. **F2** exports the track. |
| Дубликаты (Duplicates) | Mark files on one or both sides. With no marks, Commander scans both directories. Matches are verified byte by byte. |
| Markdown | Select a file to see the source and formatted text together. **F6** and **F7** move between headings. **F5** reloads the file. |
| Навигатор JSON (JSON navigator) | Select a node. **F2** folds a branch. **Enter** jumps to its value in the source. |
| Пакетная обработка фото (Batch photos) | Mark pictures. **F4** sets the size, **F6** cycles formats, **F5** tries a conversion, **F2** creates copies. |
| GIF in LMX Paint | In the window edition press **F4** on a picture, then **F3**. **Insert** duplicates a frame, **↑ ↓** move it, **F4** sets the delay in hundredths of a second. **Space** plays the animation. |

Paint, Math, the on-screen keyboard and MP3 playback are available in the windowed edition. **LMX IDE** checks syntax and runs drafts. The step debugger is not yet available.

<a id="pair"></a>
## Work with someone on another computer

For shared Mix documents, open the `LMX` folder of the full desktop build. In the windowed macOS build, run the commands beside `LMX Commander.app`.

Replace `192.168.1.20` with the owner's address on your local network. On Windows, use `.\lmx.exe` wherever you see `./lmx`.

1. The **owner** runs `./lmx init` once, then `./lmx offer: "192.168.1.20"`. On the second computer, the **guest** runs `./lmx join: "192.168.1.20"`.
2. The owner reads the 12 characters to the guest over the phone. The guest types them and tells the owner when `Code matches` appears. The guest types `YES` first, then the owner does the same. Wait for `Both machines pinned`. This pairs the computers. The owner still chooses who may use each document.
3. The owner starts `./lmx documents: "192.168.1.20"` and leaves it running. Start Commander with `./lmx` and press **Alt+N**. The owner keeps **Owner** selected. The guest presses **Tab** to select **Guest**. Both enter `192.168.1.20` and press **Enter**. Pairing uses TCP port 4480 and shared documents use TCP port 4481.
4. The owner presses **Alt+N**, then **F7**, types a name and presses **Enter**. Press **F4** to edit, **F2** to save and **Esc** to return.
5. Select the document, press **F8**, then **1**, and choose a permission. Use **1** for reading, **2** for suggesting changes or **3** for editing. Give the guest the complete single-use code, including the digits before the hyphen. It expires in ten minutes. The guest presses **Alt+N**, **F8**, **2**, types the code and presses **Enter**. To remove access, the owner presses **F9**, selects the guest and presses **Enter**, then **0**.

To connect at startup in a terminal, the owner runs `./lmx hostPanel: "192.168.1.20"` and the guest runs `./lmx panel: "192.168.1.20"`. To connect in a window, use `hostWindow:` and `window:` respectively in the windowed build.

**Bulk editing.** Open a shared document with **F4** and save your draft. Press **Ctrl+F**, type the search text and press **Enter**. Press **Tab** and type the replacement. **F4** replaces one match and **F7** replaces all matches, skipping text another editor has already changed. Press **Esc** to close the search and **Ctrl+Z** to undo the entire replacement.

Next time, repeat only step 3. To work alone, run `./lmx init` once and use the owner's commands in step 3 with `127.0.0.1`.

<a id="data"></a>
## Keys and LMX updates

Starting with 233-r12, desktop Commander stores its data in the `data` folder beside the main `lmx` or `lmx.exe` launcher. In the windowed macOS build, this folder sits beside `LMX Commander.app`. In Terminal, it sits inside `LMX`. Each Android APK uses its own `filesDir/data`. If you move the desktop program to another folder, move `data` with it.

Your sharing profile lives in `data/machines`. If you set `LMX_KIT_HOME`, that folder takes precedence. **Never send anyone your profile, private keys or journal keys.** Use an invitation code to share a document.

Before updating, save your work, close Commander and stop the document service with **Ctrl+C**. Back up the entire `data` folder and any separate profile you configured. Extract the new archive, replacing the program files and keeping `data` intact.

**When upgrading from an older version**, copy your data manually before the first launch. Your home folder is `$HOME` on Linux and macOS or `%USERPROFILE%` on Windows. Copy only the items you have, keeping the originals and avoiding overwriting newer files.

- Copy the contents of `.lmx` from your home folder into `data`. This includes your shortcuts in `app/`, your session in `lastState.lmx` and local databases.
- From your home folder, copy `.lmx-ssh.sqlite3` to `data/ssh.sqlite3` and the contents of `.lmx-modules` to `data/modules`.
- Copy `.lmx-calculator-left.vars` and `.lmx-calculator-right.vars` into `data` as `calculator-left.vars` and `calculator-right.vars`. If a rename operation was interrupted, also copy `.lmx-rename.pending` to `data` under its original name.
- Copy the entire profile from `$HOME/.lmx-machines` or `%LOCALAPPDATA%\LMX-Machines` to `data/machines`, including the journal and keys. On Linux and macOS keep the profile directory at mode `0700`. If you still use `LMX_KIT_HOME`, leave the profile in place.

Run `./lmx check` and restart the service as before. You can skip initialization and pairing. If the journal is busy, stop the previous service.
