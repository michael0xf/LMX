# Sourced by packages.sh in a native macOS shell. Use the same two
# translations and compiler flags as embedded-desktop.yml.
export MACOSX_DEPLOYMENT_TARGET=11.0 CXX=g++-15
export HOSTCC="$work/lmx-gcc" CC="$work/lmx-gcc" RELEASE_TARGET=mac
cat > "$HOSTCC" <<'CC'
#!/bin/sh
exec gcc-15 -std=gnu11 -D_DARWIN_C_SOURCE -static-libgcc "$@"
CC
cat > "$work/sdk-gcc" <<'CC'
#!/bin/sh
exec "$HOSTCC" -Os "$@"
CC
chmod +x "$HOSTCC" "$work/sdk-gcc"
"$HOSTCC" $CFLAGS -Wl,-stack_size,0x4000000 -I"$work/tool" -o "$tool" tools/lmx_dev/tool_main.c $LIBS
"$tool" about | cmp LICENSE -
src="$PWD/src"
for name in first host; do
    next="$work/$name"
    mkdir "$next"
    "$tool" "$src/tool/recipe.lm2" "$src/kernel" "$src/tool/tool-program.lm2" "$next"
    lmx_target "$next/lmx.build" ""
    "$HOSTCC" $CFLAGS -O0 -Wl,-stack_size,0x4000000 "$next/lmx.c" -o "$next/lmx" $LIBS
    tool="$next/lmx"
done
cmp "$work/first/lmx.lmx" "$work/host/lmx.lmx"
cmp "$work/first/lmx.build" "$work/host/lmx.build"
export CC="$work/sdk-gcc" SDL_CC=clang FONT_CC=clang PLATFORM_CC=clang
