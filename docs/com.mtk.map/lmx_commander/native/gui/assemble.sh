#!/bin/sh
# The terminal and SDL share the layout, cell writer and action handlers.
# Only substitute device entry/exit, event delivery and device-specific help.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
src=$1
{
    sed -n '1,/^    device:$/p' "$src/console.lm2"
    echo '        return: int'
    cat "$here/device.lm2"
    awk '/^        pixelsX:$/ { keep=1 } /^    (event|poll):$/ { exit } keep' "$src/console.lm2"
    cat "$here/event.lm2"
} > "$src/console.new"
mv "$src/console.new" "$src/console.lm2"
sed -e 's/Шрифт и размер символов задаёт эмулятор терминала./Масштаб · Ctrl с колесом, плюсом или минусом. Ctrl+0 возвращает высоту документа./' \
    -e 's/LMX Commander needs a terminal/LMX Commander could not open the SDL window/' \
    "$src/window.lm2" > "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
# A real PTY/ConPTY owns a libvterm screen. Pipe logs remain plain text.
cat "$here/screen.lm2" >> "$src/sessions.lm2"
sed 's/NcConsole\\line\\put(y + 1 0 w 3 NcSessions\\screen\\line(id y))/NcSessions\\display\\paint(id y (y + 1) 0 w)/' "$src/window.lm2" > "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
awk -f "$here/picture.awk" "$src/window.lm2" > "$src/window.new"
cat "$here/picture.lm2" >> "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
awk -f "$here/dock.awk" "$src/window.lm2" > "$src/window.new"
cat "$here/dock.lm2" >> "$src/window.new"
mv "$src/window.new" "$src/window.lm2"
