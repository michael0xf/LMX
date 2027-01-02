# Free Pascal · ABI 1

The unit declares the C entry points in exports.txt using cdecl and the target C types.
For Windows use a Win32 compiler with the 32-bit DLL. In the extracted SDK
root, run

    fpc -Fupascal -FE. pascal/checkpas.pas
    checkpas.exe

Keep lmx.dll beside checkpas.exe. The test reads and updates a counter,
serializes the document and copies a binary value with an embedded NUL.
Use UTF-8 for text and keys. Lengths count bytes. Release every returned
value before closing the context. LmxCopy copies the complete borrowed
view into a RawByteString while its owner is alive.

On Linux build with the matching native Free Pascal compiler and library.

    fpc -Fupascal -Fl. -FE. pascal/checkpas.pas
    LD_LIBRARY_PATH=. ./checkpas

## Windows NT 4.0 SP6a

Free Pascal 3.2.2 normally imports OpenThread at startup. NT 4.0 lacks
this function. Build a private copy of the Win32 RTL with the optional
debugger lookup resolved dynamically. This only affects the Pascal host.
The DLL itself needs no changes. For an i386 cross compiler on Linux,
start with a fresh FPC 3.2.2 source tree and its generated makefiles.

    python3 pascal/nt4rtl.py "$FPCSRC"
    make -C "$FPCSRC/rtl/win32" clean all FPC="$PPCROSS386" FPCDIR="$FPCSRC" OS_TARGET=win32 CPU_TARGET=i386 BINUTILSPREFIX=i686-w64-mingw32- OPT=-n
    "$PPCROSS386" -n -Twin32 -Fu"$FPCSRC/rtl/units/i386-win32" -Fupascal -FE. pascal/checkpas.pas

Run checkpas.exe in the same directory as lmx.dll. The tested output is
"Free Pascal ABI 1 OK, count: 42".
