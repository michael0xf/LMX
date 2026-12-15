#!/usr/bin/env bash
# Darwin host C driver for the L2 seed and recipe builds (Mac self-build, 5 Dec 2026).
# The linux seed and the recipe lines assume a GNU toolchain:
#   * Apple's fortified headers rewrite strcat/strcpy as macros; the generated C also
#     declares those names as functions, so the default fortify level fails to compile.
#   * Apple ld rejects -Wl,--strip-debug (GNU ld). Map it to -Wl,-S.
# LM_CC / LMX_GCC / CC may point here; the real compiler is LMX_DARWIN_CC, else clang, else gcc.
set -eu
CC_BIN=${LMX_DARWIN_CC:-}
if [[ -z $CC_BIN ]]; then
  if command -v clang >/dev/null 2>&1; then CC_BIN=$(command -v clang)
  elif command -v gcc >/dev/null 2>&1; then CC_BIN=$(command -v gcc)
  else
    echo "darwin_cc.sh: no clang/gcc on PATH" >&2
    exit 127
  fi
fi
HERE=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
args=(-D_FORTIFY_SOURCE=0 -include "$HERE/darwin_pthread_shim.h")
for a in "$@"; do
  case "$a" in
    -Wl,--strip-debug) args+=(-Wl,-S) ;;
    -D_FORTIFY_SOURCE=*) ;; # keep fortify off; a later value must not revive Apple's macros
    -Werror=discarded-qualifiers) args+=(-Werror=ignored-qualifiers) ;; # GCC name; clang's twin
    --param) skip_param=1 ;; # Apple clang rejects GCC --param; drop the option and its value
    *)
      if [[ ${skip_param:-0} == 1 ]]; then skip_param=0
      else args+=("$a")
      fi ;;
  esac
done
exec "$CC_BIN" "${args[@]}"
