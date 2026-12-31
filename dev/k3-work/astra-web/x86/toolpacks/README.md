# Optional GCC and Python downloads for LMX x86

Keep release binaries out of Git and out of Full and Compact. The source
bundle LMX-x86-tool-sources-r1.zip is a separate asset in lmx-downloads.
It includes upstream sources, notices, LMX/SOURCE.ZIP and the adapter sources.
The MinGW and DJGPP binary inputs and digests are pinned in ../native-tools.sh.
NT uses only GNU as and ld built here from binutils 2.28 instead of TDM binaries.
The NT runtime uses the C API of CPython 2.4.4. DOS uses the MicroPython
1.24.1 embedding port with the LMX integer adapter linked statically.

Use the full LMX checkout and extracted Terminal Compact (NT) and
Terminal Full (FreeDOS) kits. The r1 tools used 233-r24 as input.
The build also works with 233-r25. On Linux x86-64 install the i686-w64-mingw32
and i586-pc-msdosdjgpp cross compilers, a native C build environment, 7zz,
GNU tar, gzip, xz, bzip2, Python 3, curl, unzip, flex and bison. Use an
absolute cache path and a fresh writable directory outside the repository.
You can prefill WORK/sources from the source bundle.

    bash dev/k3-work/astra-web/x86/toolpacks/build.sh HOST_LMX NT_COMPACT FREEDOS/LMX WORK CACHE

WORK/tools contains the ZIPs and a TSV manifest. Verify them in guests
before publishing. A repeat build from 233-r25 produced the same two GCC
ZIPs. Python builds can differ in timestamps, adapter libraries and notices.
Verify the published ZIPs against the signed catalogue. Allocate new
asset names and register the new digests for each different binary revision.
Keep the matching sources available for as long as the binaries are distributed.
