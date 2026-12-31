# LMX Commander · Linux RV64GC · musl · SDL3

This experimental window edition runs on a 64-bit RISC-V Linux desktop
with the LP64D ABI. Keep all files together in a writable directory.
Start the graphical session and run `./lmx` from the extracted LMX directory.

On Alpine Linux 3.24 with the community repository enabled, install the
desktop libraries and a fixed-pitch font, for example with:

```sh
apk add sdl3 fontconfig freetype harfbuzz font-dejavu libx11 libxext libxrender \
    libxcursor libxfixes libxi libxrandr libxscrnsaver libxtst libxkbcommon
```

The desktop supplies musl, SDL3, the font stack and X11 libraries. The
package includes the Commander graph, local SQLite catalogue, font adapter
and image codecs. Sound playback and native remote database clients are
disabled. Press Tab to switch panes, Enter to open a directory, F7 to
create a directory and F10 to exit.

## Rebuilding and testing

Run `bash tools/embedded/rv64/graphics.sh OUTPUT_DIRECTORY` from the source
tree on x86-64 Linux. The **RV64 Commander graphics** workflow lists the
host packages. The build uses the same pinned Zig compiler as the RV64
terminal. To reuse local inputs, set ZIG_RV to the absolute path of Zig
0.15.2 and RV_APK_CACHE to an absolute directory of Alpine packages.
Each Alpine archive is checked against graphics-apks.txt before extraction.
These files are for linking and QEMU tests only.

The test launches the packaged executable under qemu-riscv64 on a private
X11 display, navigates to a nested directory and creates a folder with F7.
The test runs without a special SDL test driver. Physical hardware and
native Wayland sessions have not been tested.
