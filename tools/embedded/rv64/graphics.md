# LMX Commander · Linux RV64GC · musl · SDL3

Extract the whole LMX directory on 64-bit RISC-V Linux (LP64D). Keep the
files together and run `./lmx` from a graphical session. The desktop must
provide an X11 or XWayland display. Fontconfig selects desktop fonts first.
When no monospace match is available, FreeType opens the DejaVu Sans Mono
face embedded in `libncfont.so`. See `licenses/DejaVuSansMono.txt`.

The static launcher locates the packaged musl loader next to itself and
starts `lmx-gui` with the package as its library path. The archive includes
SDL3, X11 and Wayland client libraries, Fontconfig, FreeType, HarfBuzz,
image codecs, the Commander graph and the local SQLite catalogue. Installing
musl or the corresponding desktop libraries separately is unnecessary.
See `licenses/linux-runtime.txt` for sources and replacement of shared
libraries.

Sound playback uses the built-in miniaudio engine and bundled PulseAudio
and ALSA client libraries. Audio output requires a compatible sound server
or ALSA device and configuration. The GUI can start without a sound server.
MySQL (Trilogy), PostgreSQL (libpq) and MongoDB (libmongoc and libbson)
are linked into the program along with OpenSSL, zlib and c-ares. Run
`./lmx --db-clients` to check the clients without a database server.

Press Tab to switch panes, Enter to open a directory, F7 to create a
directory and F10 to exit.

## Rebuilding and testing

Run `bash tools/embedded/rv64/graphics.sh OUTPUT_DIRECTORY` from the source
tree on x86-64 Linux. The **RV64 Commander graphics** workflow lists the
host packages. The build uses the same pinned Zig compiler as the RV64
terminal. To reuse local inputs, set ZIG_RV to the absolute path of Zig
0.15.2 and RV_APK_CACHE to a directory for Alpine packages and sources.
The RV64 package checksums in `graphics-apks.txt` select a subset of the
shared `native/gui/musl-runtime.tsv` manifest. Both binary packages and
source archives for license notices are verified before extraction.

The test runs the packaged loader and GUI under qemu-riscv64 with an empty
prefix and empty Fontconfig directory on a private X11 display without a
sound server. It navigates to a nested directory, creates a folder with
F7 and exits with F10. The workflow also checks the
ELF dependency graph before archiving. Physical hardware and native Wayland
sessions have not been tested.

## Embedding the language

The independent `abi/` directory contains `liblmx.so`, ABI 1 headers,
adapter sources and examples for a Linux RV64GC musl host. See `abi/ABI.md`.
Commander itself does not require a separate installation of this library.
