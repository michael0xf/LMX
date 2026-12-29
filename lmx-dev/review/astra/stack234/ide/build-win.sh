#!/bin/bash
# From a complete LMX tree with the client patch applied, on Linux x86-64.
# The isolated copies keep the compiler, its catalogue cache and the SQLite
# wrapper out of the checkout. The target is Windows x64 with the Universal CRT.
set -euo pipefail
[[ $# = 3 ]] || { echo "usage: bash $0 TINYCC_GIT TOOL NEW_DIR" >&2; exit 2; }
root=$PWD
here=$(cd "$(dirname "$0")" && pwd)
src=$(realpath "$1")
tool=$(realpath "$2")
out=$(realpath -m "$3")
[[ "$out" != *" "* && "$root" != *" "* ]] || { echo "Choose paths without spaces" >&2; exit 2; }
n=docs/com.mtk.map/lmx_commander/native
test -f "$n/win_check.sh"
test -f "$n/tests/ide-breaks.sh"
test -x "$tool"
mkdir "$out"
mkdir "$out"/{tool,tinycc,legacy}
cp "$tool"{,.c,.lmx,.build} "$out/tool/"
ulimit -s 65536
pin=62c30a4a13166dcd5f6b95f4de47a187a59c3043
git -C "$src" archive "$pin" | tar xf - -C "$out/tinycc"
(
    cd "$out/tinycc"
    ./configure --prefix="$out/host"
    make -j2 tcc libtcc1.a
    make -j2 cross-x86_64-win32
)
sql=third_party/lmx_c99_compact/vendor/sqlite3
mkdir -p "$out/$sql"
cp "$sql/lmx_sqlite3.c" "$out/$sql/"
(cd "$out" && git apply "$here/sqlite.patch")
ln -s ../tinycc/win32/include/sys/unistd.h "$out/legacy/unistd.h"
cat > "$out/legacy/advapi32.def" <<'END_FILE'
LIBRARY advapi32.dll
EXPORTS
CryptAcquireContextA
CryptGenRandom
CryptReleaseContext
END_FILE
cat > "$out/legacy/bcrypt.h" <<'END_FILE'
#include <windows.h>
#include <sys/timeb.h>
#ifndef PROV_RSA_FULL
#define PROV_RSA_FULL 1
typedef ULONG_PTR HCRYPTPROV;
DECLSPEC_IMPORT BOOL WINAPI CryptAcquireContextA(HCRYPTPROV *, LPCSTR, LPCSTR, DWORD, DWORD);
DECLSPEC_IMPORT BOOL WINAPI CryptGenRandom(HCRYPTPROV, DWORD, BYTE *);
DECLSPEC_IMPORT BOOL WINAPI CryptReleaseContext(HCRYPTPROV, DWORD);
#endif
END_FILE
cat > "$out/legacy/byteswap.c" <<'END_FILE'
/* The older TinyCC declares this intrinsic without implementing it. */
unsigned long long _byteswap_uint64(unsigned long long x) {
    x = (x >> 32) | (x << 32);
    x = ((x >> 16) & 0x0000ffff0000ffffULL) | ((x & 0x0000ffff0000ffffULL) << 16);
    return ((x >> 8) & 0x00ff00ff00ff00ffULL) | ((x & 0x00ff00ff00ff00ffULL) << 8);
}
END_FILE
cat > "$out/legacy/crt.def" <<'END_FILE'
LIBRARY msvcrt.dll
EXPORTS
_ftelli64
END_FILE
cat > "$out/legacy/extra.def" <<'END_FILE'
LIBRARY kernel32.dll
EXPORTS
CompareStringOrdinal
InitializeSRWLock
WakeAllConditionVariable
SleepConditionVariableSRW
END_FILE
cat > "$out/legacy/math.def" <<'END_FILE'
LIBRARY ucrtbase.dll
EXPORTS
nan
remainder
remquo
atanh
cbrt
log2
strtoimax
strtoll
END_FILE
cat > "$out/legacy/port.h" <<'END_FILE'
double __cdecl atanh(double);
int __cdecl rand_s(unsigned int *);
struct tm;
int __cdecl _gmtime64_s(struct tm *, const long long *);
#define gmtime_s _gmtime64_s
END_FILE
cat > "$out/legacy/scalar.h" <<'END_FILE'
/* Preserve CRT target declarations. These units have portable loops as
   well as SSE2 and CPUID paths that the 0.9.27 Win32 headers lack. */
#include <_mingw.h>
#undef _M_X64
#undef __x86_64__
#define XXH_VECTOR 0
END_FILE
cat > "$out/legacy/sdk.h" <<'END_FILE'
#include <windows.h>
DECLSPEC_IMPORT int WINAPI CompareStringOrdinal(LPCWCH, int, LPCWCH, int, BOOL);
#ifndef PROCESS_QUERY_LIMITED_INFORMATION
#define PROCESS_QUERY_LIMITED_INFORMATION 0x1000
#endif
typedef struct { void *Ptr; } SRWLOCK, CONDITION_VARIABLE;
#define SRWLOCK_INIT {0}
DECLSPEC_IMPORT VOID WINAPI AcquireSRWLockExclusive(SRWLOCK *);
DECLSPEC_IMPORT VOID WINAPI ReleaseSRWLockExclusive(SRWLOCK *);
DECLSPEC_IMPORT VOID WINAPI InitializeConditionVariable(CONDITION_VARIABLE *);
DECLSPEC_IMPORT VOID WINAPI WakeConditionVariable(CONDITION_VARIABLE *);
DECLSPEC_IMPORT VOID WINAPI InitializeSRWLock(SRWLOCK *);
DECLSPEC_IMPORT VOID WINAPI WakeAllConditionVariable(CONDITION_VARIABLE *);
DECLSPEC_IMPORT BOOL WINAPI SleepConditionVariableSRW(CONDITION_VARIABLE *, SRWLOCK *, DWORD, ULONG);
#undef InterlockedExchangeAdd
DECLSPEC_IMPORT LONG WINAPI InterlockedExchangeAdd(LONG volatile *, LONG);
END_FILE
cat > "$out/hostcc" <<'EOF'
#!/bin/bash
set -eu
d=$(dirname "$0")/tinycc
exec "$d/tcc" -B"$d" "$@" -I"$LMX_SLJIT"
EOF
cat > "$out/pe-cc" <<'EOF'
#!/bin/bash
set -eu
d=$(dirname "$0")
c=$d/tinycc
case "${1:-}" in -ar) exec "$c/x86_64-win32-tcc" "$@" ;; esac
args=()
for arg; do
    case "$arg" in
        */product/lmx.c)
            # A stale copy of the Tool can still produce a valid PE with
            # only a sentinel in this table. Test the actual application C.
            LC_ALL=C awk '
                /^static const lm_c_row lm_program_c_rows\[/ {
                    n=$0
                    sub(/^.*lm_program_c_rows\[/,"",n)
                    sub(/\].*$/,"",n)
                    print "lm_program_c_rows[" n "]"
                    if (n+0 > 1 && index($0, "{\"puts\",") &&
                        index($0, "{\"strlen\",") && index($0, "{\"nc_dbg_prepare\",") &&
                        index($0, "{\"nc_view_key\",")) valid=1
                }
                END {
                    if (!valid) {
                        print "Missing C calls for the IDE. Rebuild the Tool with its own kernel." > "/dev/stderr"
                        exit 1
                    }
                }
            ' "$arg"
            sha256sum "$arg"
            args+=(-I"$d/third_party/lmx_c99_compact/vendor/sqlite3"
                -include "$d/legacy/sdk.h" "$d/legacy/extra.def" "$d/legacy/math.def"
                "$d/legacy/crt.def" "$d/legacy/byteswap.c") ;;
        */geodesic.c|*/pdfio-*.c|*/random_rand_s.c)
            args+=(-include "$d/legacy/port.h") ;;
        */tif_predict.c|*/xxhash.c|*/port_photo.c)
            args+=(-include "$d/legacy/scalar.h") ;;
    esac
done
exec "$c/x86_64-win32-tcc" -B"$c/win32" "${args[@]}" "$@" -I"$LMX_SLJIT" \
    -I"$d/legacy" -I"$c/include" -I"$c" -L"$c" -L"$d/legacy"
EOF
chmod +x "$out"/{hostcc,pe-cc}
export CC="$out/pe-cc" HOSTCC="$out/hostcc"
export LMX_SLJIT="$root/third_party/sljit/sljit_src"
export LMX_START=full LMX_DB_CLIENTS=0
export ATOMIC=$(gcc -print-file-name=libatomic.so.1)
test -f "$ATOMIC"
# Probe the Windows mailbox in the complete kernel, independently of the
# includes and import libraries carried by a full Commander application.
c=$out/tinycc
read -ra flags <<<"$(sed -n 's/^win.switches=//p' "$out/tool/lmx.build" | tr -d '\r')"
[[ ${#flags[@]} -gt 0 ]]
"$c/x86_64-win32-tcc" -B"$c/win32" "${flags[@]}" \
    -include "$out/legacy/sdk.h" "$out/legacy/extra.def" \
    "$root/lmx-dev/libraries/install/https/win/kernel32.def" \
    -I"$LMX_SLJIT" -I"$c/include" -I"$c" -L"$c" \
    -o "$out/tool/lmx.exe" "$out/tool/lmx.c"
objdump -f "$out/tool/lmx.exe" | grep -F 'file format pei-x86-64'
sha256sum "$out/tool/lmx.c" "$out/tool/lmx.exe"
sh "$n/win_check.sh" --no-graphics --no-audio "$out/tool/lmx" "$out/check"
cd "$out/check"
for pe in lmx_commander.exe test_files.exe test_sessions.exe test_console.exe; do
    test -s "$pe"
    objdump -f "$pe" | grep -F 'file format pei-x86-64'
done
# Omit the large unwind dump following the imports.
objdump -p lmx_commander.exe | sed '/The Function Table/,$d' > ../imports.txt
grep -E '^SizeOfStackReserve[[:space:]]+0*800000$' ../imports.txt
for fn in InitializeSRWLock AcquireSRWLockExclusive ReleaseSRWLockExclusive \
          SleepConditionVariableSRW WakeAllConditionVariable InterlockedExchangeAdd; do
    grep -E "[[:space:]]$fn$" ../imports.txt
done
test -s lmx_commander.sqlite
sha256sum *.exe lmx_commander.lmx
