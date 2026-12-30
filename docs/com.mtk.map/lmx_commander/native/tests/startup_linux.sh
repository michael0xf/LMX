#!/bin/sh
# Black-box check of a Linux GUI release. Run as sh startup_linux.sh /path/to/window/lmx
set -eu
app=$(realpath "$1")
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
cd "$scratch"
mkdir Left Right
export LMX_APP_DIR="$scratch" HOME="$scratch" LMX_LEFT=Left LMX_RIGHT=Right LC_ALL=C.UTF-8
unset LMX_COMMANDER_API LMX_COMMANDER_PIPE LMX_COMMANDER_SOCKET DISPLAY WAYLAND_DISPLAY
fail() { printf '%s\n' "$1" >&2; cat err >&2; exit 1; }
expect_failure() {
    code=$1
    text=$2
    shift 2
    status=0
    timeout -k 1 60 env SDL_VIDEO_DRIVER=nonexistent "$@" "$app" >out 2>err || status=$?
    [ "$status" = "$code" ] && [ ! -s out ] && grep -Fq "$text" err || fail "status $status expected $code and $text"
    cat err
}
expect_failure 3 'cannot open left directory: absent-left' LMX_LEFT=absent-left
expect_failure 3 'cannot open right directory: absent-right' LMX_RIGHT=absent-right
expect_failure 4 './terminal/lmx'
grep -q '^SDL3:' err || fail 'SDL unavailable'
timeout -k 1 60 "$app" about >out 2>err || fail 'about failed'
[ ! -s err ] && grep -Fq 'MIT License' out || fail 'about output changed'
echo 'startup errors and about OK'
