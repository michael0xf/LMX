#!/bin/sh
# Build a static single-process APR profile. Use only DJGPP dependencies
# for the bundled configure probes. Generated headers remain in OUT/include.
set -eu
[ "$#" = 5 ] || { echo 'usage: build.sh OUT WATT LIBZ_A LIBEXPAT_A LIBSODIUM_A' >&2; exit 2; }
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
kit=$root/third_party/lmx_c99_compact
mkdir -p "$1"
out=$(cd "$1" && pwd)
watt=$(cd "$2" && pwd)
zlib=$(realpath "$3")
expat=$(realpath "$4")
sodium=$(realpath "$5")
for lib in "$watt/lib/libwatt.a" "$zlib" "$expat" "$sodium"; do test -s "$lib"; done
work=$(mktemp -d "$out/.apr.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
trap 'exit 1' INT TERM HUP
jobs=${JOBS:-4}
host=i586-pc-msdosdjgpp
export CC=$host-gcc AR=$host-ar RANLIB=$host-ranlib NM=$host-nm
export CFLAGS="-Os -march=i386 -std=gnu99 -ffile-prefix-map=$work=."
cmake "-DKIT=$kit" "-DWORK=$work" -P "$here/prepare.cmake"
python3 -B "$here/prepare.py" "$work"

cmake -S "$work/xml-source" -B "$work/xml" \
    -DCMAKE_SYSTEM_NAME=Generic -DCMAKE_SYSTEM_PROCESSOR=i386 \
    "-DCMAKE_C_COMPILER=$CC" "-DCMAKE_AR=$(command -v "$AR")" "-DCMAKE_RANLIB=$(command -v "$RANLIB")" \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DBUILD_SHARED_LIBS=OFF \
    -DLIBXML2_WITH_PROGRAMS=OFF -DLIBXML2_WITH_TESTS=OFF -DLIBXML2_WITH_PYTHON=OFF \
    -DLIBXML2_WITH_DOCS=OFF -DLIBXML2_WITH_LEGACY=ON -DLIBXML2_WITH_SCHEMATRON=ON \
    -DLIBXML2_WITH_TLS=OFF -DLIBXML2_WITH_THREADS=OFF -DLIBXML2_WITH_MODULES=OFF \
    -DLIBXML2_WITH_ICONV=OFF -DLIBXML2_WITH_ZLIB=ON "-DZLIB_INCLUDE_DIR=$kit/vendor/zlib" \
    "-DZLIB_LIBRARY=$zlib" "-DZLIB_LIBRARY_RELEASE=$zlib" \
    -DCMAKE_INSTALL_SYSCONFDIR=/dev/env/DJDIR/etc "-DCMAKE_INSTALL_PREFIX=$work/xml-out"
cmake --build "$work/xml" --parallel "$jobs"
cmake --install "$work/xml"

mkdir -p "$work/runtime" "$work/util" "$work/expat/lib" "$work/expat/include"
cp "$expat" "$work/expat/lib/libexpat.a"
cp "$kit/vendor/expat/lib/expat.h" "$kit/vendor/expat/lib/expat_external.h" "$work/expat/include/"
build=$(sh "$work/apr-source/build/config.guess")
export CPPFLAGS="-D_STRUCT_TIMESPEC -I$watt/inc"
# Passing whole archive paths to libtool would embed them as ar members.
export LDFLAGS="-L$watt/lib -L$(dirname "$sodium")"
export LIBS="-lwatt -lsodium"
cd "$work/runtime"
# DJGPP 2.05 has no POSIX fork, Unix sockets, shared memory or TCP_CORK.
# Select mutex-protected 386 arithmetic (no xadd/cmpxchg).
ac_cv_file__dev_zero=no ac_cv_func_fork=no ac_cv_define_sockaddr_un=no \
    ac_cv_strerror_r_rc_int=yes apr_cv_tcp_nodelay_with_cork=no \
    apr_cv_process_shared_works=no apr_cv_mutex_robust_shared=no \
    CFLAGS="$CFLAGS -DUSE_ATOMICS_GENERIC" \
    sh "$work/apr-source/configure" --build="$build" --host="$host" --prefix="$work/apr-out" \
    --disable-shared --enable-static --disable-dso --disable-threads --disable-other-child \
    --disable-timedlocks --disable-ipv6 --disable-pool-debug --disable-lfs '--with-devrandom=RANDOM$'
make -j"$jobs" EXTRA_CPPFLAGS="-DLMX_DOS_FULL_THREADS=1 -I$root/dev/k3-work/astra-web/x86/dos/threads"
make install

cd "$work/util"
sh "$work/apu-source/configure" --build="$build" --host="$host" --prefix="$work/apu-out" \
    --with-apr="$work/apr-out" --with-expat="$work/expat" --disable-util-dso \
    --without-ldap --without-crypto --without-pgsql --without-mysql --without-sqlite3 \
    --without-sqlite2 --without-oracle --without-odbc --without-gdbm --without-ndbm \
    --without-berkeley-db --with-dbm=sdbm
make -j"$jobs"
make install

cd "$work"
mkdir -p "$out/include"
for archive in xml-out/lib/libxml2.a apr-out/lib/libapr-1.a apu-out/lib/libaprutil-1.a; do
    "$AR" t "$archive" > members
    if ! test -s members || grep -Ev '\.(obj|o)$' members; then
        echo "Invalid object list for $archive" >&2
        exit 1
    fi
    cp "$archive" "$out/"
done
cp -R xml-out/include/. apr-out/include/. apu-out/include/. "$out/include/"
