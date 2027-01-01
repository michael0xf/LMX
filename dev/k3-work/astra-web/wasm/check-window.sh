#!/bin/sh
# Run on a private display with xvfb-run. Verify actual WASM display round trips.
set -eu
tmp=$(mktemp -d)
app=
finish() {
    if [ -n "$app" ]; then kill "$app" 2>/dev/null || :; fi
    rm -rf "$tmp"
}
trap finish EXIT
mkdir -p "$tmp/left/inside" "$tmp/right"
printf 'Привет, WASI\n' >"$tmp/left/inside/Пример.txt"
printf 'Right\n' >"$tmp/right/right.txt"
node "$1/commander.mjs" --gui "$tmp/left" "$tmp/right" &
app=$!
wait_title() {
    i=0
    while [ "$i" -lt 100 ]; do
        win=$(xdotool search --onlyvisible --name '^LMX Commander' 2>/dev/null | head -1)
        if [ -n "$win" ] && [ "$(xdotool getwindowname "$win")" = "LMX Commander | $1" ]; then return; fi
        kill -0 "$app"
        sleep .1
        i=$((i + 1))
    done
    echo "Expected window for $1" >&2
    exit 1
}
wait_title "$tmp/left"
xdotool windowfocus --sync "$win"
xdotool windowsize --sync "$win" 880 550
xdotool mousemove --window "$win" 50 33 click --repeat 2 --delay 100 1
wait_title "$tmp/left/inside"
xdotool key Down F3
wait_title Пример.txt
xdotool key Escape Tab
wait_title "$tmp/right"
xdotool key Return
wait_title right.txt
xdotool key Escape F4
wait_title "Edit right.txt"
xdotool key Home
xdotool type --delay 80 "abc"
xdotool key F2
wait_title "$tmp/right"
grep -Fx abcRight "$tmp/right/right.txt"
xdotool key F7
wait_title "New directory"
xdotool type --delay 60 "testdir"
xdotool key Return
wait_title "$tmp/right"
test -d "$tmp/right/testdir"
xdotool key F10
wait "$app"
app=
echo "Window (${LMX_WASI_WINDOW:-X11}): resize, mouse, both panels, UTF-8 viewer and exit passed"
