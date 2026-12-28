#!/bin/sh
# Build the PostgreSQL frontend with the bundled TLS libraries. On MinGW
# libpq.a is an import library. Use the frontend objects for the static kit.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
bundle=$(cd "$here/../../../../../third_party/lmx_c99_compact" && pwd)
src="$bundle/vendor/postgresql"
out=$1
ssl=$2
cc=${CC:-x86_64-w64-mingw32-gcc}
target=$("$cc" -dumpmachine)
ar=$target-ar
if [ ! -f "$out/lmx-configure.json" ]; then
    python3 "$bundle/extensions/postgresql/cmake/build_libpq.py" configure \
        --source "$src" --build "$out" --host "$target" --shell /bin/sh \
        --openssl-include "$ssl/include" --openssl-libdir "$ssl/lib" \
        --cc "$cc" --cflags "-Os -std=c99 -pedantic-errors -DWIN32=1" \
        --ar "$ar" --ranlib "$target-ranlib" --windres "$target-windres" \
        --bison bison --flex flex --m4 m4 --perl perl
fi
make -C "$out/src/common" -j"${LMX_DB_JOBS:-2}" libpgcommon_shlib.a libpgcommon.a
make -C "$out/src/port" -j"${LMX_DB_JOBS:-2}" libpgport_shlib.a libpgport.a
cd "$out/src/interfaces/libpq"
# Use exactly the object list selected by upstream for this platform.
printf 'lmx-static: $(OBJS) $(OBJS_STATIC)\n\t%s rcs %s/libpq-frontend.a $(OBJS) $(OBJS_STATIC)\n' "$ar" "$out" > lmx-static.mk
make -j"${LMX_DB_JOBS:-2}" -f Makefile -f lmx-static.mk lmx-static
# libpq supplies a private Win32 pthread shim with a different ABI. Keep
# those symbols local to the PostgreSQL objects, separate from winpthreads.
"$target-nm" -g pthread-win32.o | awk '$2 == "T" && $3 ~ /^pthread_/ {print $3, "lmx_pq_" $3}' > lmx-pq-names
test -s lmx-pq-names
"$target-objcopy" --redefine-syms=lmx-pq-names "$out/libpq-frontend.a" "$out/libpq-static.a"
